"""Download WikiText-103 and build word-level (top-30k vocab) tensors.

Pipeline:
  1. Download wikitext-103-v1.zip (~181 MB) to data/raw/wikitext-103/ (skips if present).
  2. Extract wiki.train.tokens / wiki.valid.tokens / wiki.test.tokens (already
     whitespace-tokenized text; each line is a sentence).
  3. Build vocab: top 30000 words by frequency in TRAIN only; 0 = <unk>.
  4. Tokenize each split to a flat int64 tensor; write vocab.json, meta.json.

Output: data/processed/wikitext-103-word/{train,valid,test}.pt + vocab.json + meta.json
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

import torch
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, write_json

URL = "https://s3.amazonaws.com/research.metamind.io/wikitext/wikitext-103-v1.zip"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--data-root", default="data")
    p.add_argument("--vocab-size", type=int, default=30000)
    p.add_argument("--seed", type=int, default=42)
    return p.parse_args()


def download(url: str, dest: Path) -> None:
    if dest.exists():
        print(f"already downloaded: {dest}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"downloading {url}")
    tmp = dest.with_suffix(".part")

    def hook(blocks: int, block_size: int, total: int) -> None:
        if not hasattr(hook, "bar"):
            hook.bar = tqdm(total=total, unit="B", unit_scale=True, desc="download")
        hook.bar.update(blocks * block_size - hook.bar.n)
        if blocks * block_size >= total:
            hook.bar.close()

    urllib.request.urlretrieve(url, tmp, reporthook=hook)
    tmp.replace(dest)
    print(f"saved {dest}")


def read_words(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return text.split()


def main() -> None:
    args = parse_args()
    root = Path(args.data_root)
    raw_dir = root / "raw" / "wikitext-103"
    out_dir = ensure_dir(root / "processed" / "wikitext-103-word")

    zip_path = raw_dir / "wikitext-103-v1.zip"
    download(URL, zip_path)
    if not (raw_dir / "wiki.train.tokens").exists():
        print("extracting zip")
        with zipfile.ZipFile(zip_path) as z:
            z.extractall(raw_dir)

    print("reading train words for vocab")
    train_words = read_words(raw_dir / "wiki.train.tokens")
    print(f"train words: {len(train_words)}")
    counter = Counter(tqdm(train_words, desc="count", unit="word", dynamic_ncols=True))
    vocab_words = [w for w, _ in counter.most_common(args.vocab_size)]
    word2id = {w: i + 1 for i, w in enumerate(vocab_words)}  # 0 = <unk>
    vocab = {"<unk>": 0}
    vocab.update({w: i + 1 for i, w in enumerate(vocab_words)})
    (out_dir / "vocab.json").write_text(json.dumps(vocab), encoding="utf-8")
    print(f"vocab size: {len(vocab)}")

    sizes = {}
    for split, fname in (("train", "wiki.train.tokens"), ("valid", "wiki.valid.tokens"), ("test", "wiki.test.tokens")):
        words = read_words(raw_dir / fname)
        ids = torch.empty(len(words), dtype=torch.long)
        unk = 0
        for i, w in enumerate(tqdm(words, desc=f"tokenize {split}", unit="word", dynamic_ncols=True)):
            wid = word2id.get(w, 0)
            ids[i] = wid
            unk += int(wid == 0)
        torch.save(ids, out_dir / f"{split}.pt")
        sizes[split] = len(words)
        print(f"{split}: {len(words)} tokens, unk rate {unk / max(1, len(words)):.4%}")

    write_json(
        out_dir / "meta.json",
        {
            "dataset": "wikitext-103",
            "tokenization": "word-level (whitespace), top-{args.vocab_size} vocab from train, 0=<unk>",
            "vocab_size": len(vocab),
            "sizes": sizes,
            "url": URL,
            "seed": args.seed,
        },
    )
    print(f"done: {out_dir}")


if __name__ == "__main__":
    main()
