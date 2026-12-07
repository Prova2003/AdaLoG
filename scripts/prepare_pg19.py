"""Download a subset of PG19 (Project Gutenberg books) and tokenize with the WT103 vocab.

Pipeline:
  1. List book keys under the public deepmind-gutenberg GCS bucket (train/ prefix)
     via the anonymous XML API, paginating with the NextMarker.
  2. Download the first N books (skip already-downloaded; skip failed downloads).
  3. Strip the Gutenberg header/footer boilerplate (START/END marker lines).
  4. Tokenize words with the SHARED WikiText-103 vocab (same tokenizer across datasets).
  5. Split by book (disjoint, no leakage): train = books[0:N], valid = next N_VALID,
     test = next N_TEST books.

Output: data/processed/pg19-word/{train,valid,test}.pt + vocab.json + meta.json
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import torch
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, write_json

BUCKET = "https://storage.googleapis.com/deepmind-gutenberg"
TRAIN_PREFIX = "train/"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--data-root", default="data")
    p.add_argument("--n-books", type=int, default=6000)
    p.add_argument("--n-valid-books", type=int, default=50)
    p.add_argument("--n-test-books", type=int, default=50)
    p.add_argument("--vocab-from", default="data/processed/wikitext-103-word/vocab.json",
                   help="shared vocab json to reuse")
    return p.parse_args()


def list_books(prefix: str, limit: int) -> list[str]:
    keys: list[str] = []
    marker = ""
    with tqdm(total=limit, desc="list books", unit="book") as bar:
        while len(keys) < limit:
            url = f"{BUCKET}?prefix={urllib.parse.quote(prefix)}&max-keys=500"
            if marker:
                url += f"&marker={urllib.parse.quote(marker)}"
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=120) as r:
                root = ET.fromstring(r.read())
            for contents in root.findall("{http://doc.s3.amazonaws.com/2006-03-01}Contents"):
                key = contents.find("{http://doc.s3.amazonaws.com/2006-03-01}Key").text
                if key.endswith(".txt"):
                    keys.append(key)
                    bar.update(1)
                    if len(keys) >= limit:
                        break
            next_marker = root.find("{http://doc.s3.amazonaws.com/2006-03-01}NextMarker")
            if next_marker is None or not next_marker.text:
                break
            marker = next_marker.text
    return keys[:limit]


def download_book(key: str, dest_dir: Path) -> Path | None:
    dest = dest_dir / key.split("/")[-1]
    if dest.exists():
        return dest
    tmp = dest.with_suffix(".part")
    try:
        urllib.request.urlretrieve(f"{BUCKET}/{urllib.parse.quote(key)}", tmp)
        tmp.replace(dest)
        return dest
    except Exception as e:  # skip broken books
        tmp.unlink(missing_ok=True)
        print(f"  download failed for {key}: {e}")
        return None


def strip_gutenberg(text: str) -> str:
    lines = text.splitlines()
    start = 0
    end = len(lines)
    for i, line in enumerate(lines):
        if "*** START OF" in line.upper():
            start = i + 1
            break
    for i in range(len(lines) - 1, -1, -1):
        if "*** END OF" in lines[i].upper():
            end = i
            break
    body = "\n".join(lines[start:end]).strip()
    return body if len(body.split()) > 500 else text.strip()


def main() -> None:
    args = parse_args()
    root = Path(args.data_root)
    out_dir = ensure_dir(root / "processed" / "pg19-word")
    raw_books_dir = ensure_dir(root / "raw" / "pg19" / "books")

    vocab = json.loads(Path(args.vocab_from).read_text(encoding="utf-8"))
    word2id = {w: i for i, w in enumerate(vocab.keys())}  # vocab.json keys in id order
    print(f"shared vocab size: {len(vocab)}")

    total = args.n_books + args.n_valid_books + args.n_test_books
    keys = list_books(TRAIN_PREFIX, total)
    print(f"listed {len(keys)} books")

    def book_words(book_path: Path) -> list[str]:
        text = strip_gutenberg(book_path.read_text(encoding="utf-8", errors="replace"))
        return text.split()

    splits: dict[str, list[str]] = {"train": [], "valid": [], "test": []}
    split_map: list[tuple[str, list[str]]] = []
    for i, key in enumerate(keys):
        if i < args.n_books:
            split_name = "train"
        elif i < args.n_books + args.n_valid_books:
            split_name = "valid"
        else:
            split_name = "test"
        split_map.append((split_name, key))

    pbar = tqdm(split_map, desc="download+tokenize", unit="book", dynamic_ncols=True)
    for split_name, key in pbar:
        pbar.set_postfix(split=split_name)
        path = download_book(key, raw_books_dir)
        if path is None:
            continue
        splits[split_name].append(key)

    for split_name, keys_in_split in splits.items():
        ids_list: list[int] = []
        unk = 0
        for key in tqdm(keys_in_split, desc=f"tokenize {split_name}", unit="book", dynamic_ncols=True):
            words = book_words(raw_books_dir / key.split("/")[-1])
            for w in words:
                wid = word2id.get(w, 0)
                ids_list.append(wid)
                unk += int(wid == 0)
        ids = torch.tensor(ids_list, dtype=torch.long)
        torch.save(ids, out_dir / f"{split_name}.pt")
        print(f"{split_name}: {len(ids_list)} tokens from {len(keys_in_split)} books, unk rate {unk / max(1, len(ids_list)):.4%}")

    (out_dir / "vocab.json").write_text(json.dumps(vocab), encoding="utf-8")
    write_json(
        out_dir / "meta.json",
        {
            "dataset": "pg19-subset",
            "source": f"{BUCKET}/{TRAIN_PREFIX} (deepmind-gutenberg GCS bucket)",
            "license": "Project Gutenberg texts (public domain)",
            "n_books": {"train": len(splits["train"]), "valid": len(splits["valid"]), "test": len(splits["test"])},
            "train_keys": splits["train"],
            "valid_keys": splits["valid"],
            "test_keys": splits["test"],
            "shared_vocab_from": args.vocab_from,
            "preprocessing": "strip between *** START OF / *** END OF markers; whitespace word split",
        },
    )
    print(f"done: {out_dir}")


if __name__ == "__main__":
    main()
