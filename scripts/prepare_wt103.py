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
import csv
import json
import random
import sys
import tarfile
import urllib.request
from collections import Counter
from pathlib import Path

import torch
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, write_json

# fast.ai mirror (the original metamind S3 bucket now returns 301 without Location)
URL = "https://s3.amazonaws.com/fast-ai-nlp/wikitext-103.tgz"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--data-root", default="data")
    p.add_argument("--vocab-size", type=int, default=30000)
    p.add_argument("--valid-frac", type=float, default=0.015,
                   help="fraction of train paragraphs carved out as valid (archive has no valid split)")
    p.add_argument("--max-paragraphs", type=int, default=0,
                   help="limit paragraphs per split for testing (0 = all)")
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


def read_texts(csv_path: Path) -> list[str]:
    """fast.ai wikitext-103 csv: one quoted field per record containing
    '\n = Title = \n \n <paragraph text>'. Strip title header lines."""
    csv.field_size_limit(2**31 - 1)
    texts = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if not row:
                continue
            field = "\n".join(
                line for line in row[0].splitlines()
                if not (line.strip().startswith("=") and line.strip().endswith("=") and len(line.strip()) > 2)
            )
            if field.strip():
                texts.append(field)
    return texts


def main() -> None:
    args = parse_args()
    root = Path(args.data_root)
    raw_dir = root / "raw" / "wikitext-103"
    out_dir = ensure_dir(root / "processed" / "wikitext-103-word")

    arch_path = raw_dir / "wikitext-103.tgz"
    download(URL, arch_path)
    csv_dir = raw_dir / "wikitext-103"
    if not (csv_dir / "train.csv").exists():
        print("extracting archive")
        with tarfile.open(arch_path, "r:gz") as tar:
            tar.extractall(raw_dir, filter="data")
    train_csv = csv_dir / "train.csv"
    test_csv = csv_dir / "test.csv"
    if not train_csv.exists() or not test_csv.exists():
        raise FileNotFoundError(f"expected {train_csv} and {test_csv} after extraction")

    train_texts = read_texts(train_csv)
    test_texts = read_texts(test_csv)
    if args.max_paragraphs > 0:
        train_texts = train_texts[: args.max_paragraphs]
        test_texts = test_texts[: args.max_paragraphs]
    print(f"train paragraphs: {len(train_texts)}, test paragraphs: {len(test_texts)}")

    # archive has no valid split: carve valid-frac of train paragraphs (by paragraph, seeded)
    rng = random.Random(args.seed)
    n_valid = max(1, int(round(args.valid_frac * len(train_texts))))
    valid_sel = set(rng.sample(range(len(train_texts)), n_valid))
    valid_texts = [t for i, t in enumerate(train_texts) if i in valid_sel]
    train_texts = [t for i, t in enumerate(train_texts) if i not in valid_sel]

    print("reading train words for vocab")
    train_words = [w for t in tqdm(train_texts, desc="join train", unit="para", dynamic_ncols=True) for w in t.split()]
    print(f"train words: {len(train_words)}")
    counter = Counter(tqdm(train_words, desc="count", unit="word", dynamic_ncols=True))
    counter.pop("<unk>", None)  # archive already uses <unk>; keep id 0 reserved for it
    vocab_words = [w for w, _ in counter.most_common(args.vocab_size)]
    word2id = {w: i + 1 for i, w in enumerate(vocab_words)}  # 0 = <unk>
    vocab = {"<unk>": 0}
    vocab.update({w: i + 1 for i, w in enumerate(vocab_words)})
    (out_dir / "vocab.json").write_text(json.dumps(vocab), encoding="utf-8")
    print(f"vocab size: {len(vocab)}")

    sizes = {}
    for split, texts in (("train", train_texts), ("valid", valid_texts), ("test", test_texts)):
        words = [w for t in texts for w in t.split()]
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
