"""Download WikiText-2 raw and build a char-level tokenized dataset.

Runs on lab/home PC (needs internet). No external ML deps besides torch/numpy.

Outputs:
  data/raw/wikitext-2/{train,valid,test}.txt
  data/processed/wikitext-2-char/{vocab.json, train.pt, valid.pt, test.pt}
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

import torch
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

URLS = {
    "train": "https://raw.githubusercontent.com/pytorch/examples/master/word_language_model/data/wikitext-2/train.txt",
    "valid": "https://raw.githubusercontent.com/pytorch/examples/master/word_language_model/data/wikitext-2/valid.txt",
    "test": "https://raw.githubusercontent.com/pytorch/examples/master/word_language_model/data/wikitext-2/test.txt",
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", default=str(REPO_ROOT / "data"))
    p.add_argument("--force-download", action="store_true")
    return p.parse_args()


def download(url: str, dest: Path) -> None:
    print(f"downloading {url} -> {dest}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        total = int(r.headers.get("Content-Length", 0))
        with tqdm(total=total, unit="B", unit_scale=True, desc=dest.name) as bar:
            with dest.open("wb") as f:
                while True:
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    f.write(chunk)
                    bar.update(len(chunk))


def main() -> None:
    args = parse_args()
    data_dir = Path(args.data_dir)
    raw_dir = data_dir / "raw" / "wikitext-2"
    proc_dir = data_dir / "processed" / "wikitext-2-char"
    raw_dir.mkdir(parents=True, exist_ok=True)
    proc_dir.mkdir(parents=True, exist_ok=True)

    for name, url in URLS.items():
        dest = raw_dir / f"{name}.txt"
        if args.force_download or not dest.exists():
            download(url, dest)
        print(f"{name}: {dest} ({dest.stat().st_size} bytes)")

    train_text = (raw_dir / "train.txt").read_text(encoding="utf-8")
    chars = sorted(set(train_text))
    vocab = {ch: i for i, ch in enumerate(chars)}
    print(f"vocab size: {len(vocab)}")
    (proc_dir / "vocab.json").write_text(json.dumps(vocab, indent=2, ensure_ascii=False), encoding="utf-8")

    for name in ("train", "valid", "test"):
        text = (raw_dir / f"{name}.txt").read_text(encoding="utf-8")
        ids = torch.tensor([vocab[ch] for ch in text], dtype=torch.long)
        torch.save(ids, proc_dir / f"{name}.pt")
        print(f"{name}: {len(ids)} tokens -> {proc_dir / f'{name}.pt'}")

    print("DONE")


if __name__ == "__main__":
    main()
