"""wordfreq: print the most frequent words in text files.

The tool is run as `python3 -m wordfreq FILE... [--top N]`; with no FILE it
reads standard input. A word is a case-insensitive run of letters, digits and
apostrophes; counts are printed one per line as '<count> <word>', highest
count first, ties alphabetical.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from typing import Iterable


def tokenize(text: str) -> list[str]:
    """Split text into words: maximal runs of letters, digits and apostrophes.

    The caller case-folds if it wants case-insensitive counting; see
    count_texts.
    """
    words: list[str] = []
    start = None
    for i, ch in enumerate(text):
        if ch == "'" or ch.isalnum():
            if start is None:
                start = i
        elif start is not None:
            words.append(text[start:i])
            start = None
    if start is not None:
        words.append(text[start:])
    return words


def count_texts(texts: Iterable[str]) -> Counter[str]:
    """Count words across texts, case-insensitively."""
    counts: Counter[str] = Counter()
    for text in texts:
        counts.update(word.lower() for word in tokenize(text))
    return counts


def top_lines(counts: Counter[str], top: int) -> list[str]:
    """Format the `top` most frequent words, '<count> <word>' per line.

    Highest count first; ties in alphabetical order of the word.
    """
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [f"{count} {word}" for word, count in ranked[:top]]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="wordfreq",
        description="Print the most frequent words in FILE(s), or standard input.",
    )
    parser.add_argument(
        "files", nargs="*", metavar="FILE", help="files to read (default: stdin)"
    )
    parser.add_argument(
        "--top",
        type=int,
        default=10,
        metavar="N",
        help="print the N most frequent words (default 10)",
    )
    args = parser.parse_args(argv)
    if args.top < 1:
        parser.error("--top must be a positive integer")
    if args.files:
        texts = []
        for path in args.files:
            try:
                texts.append(_read_file(path))
            except OSError as exc:
                reason = exc.strerror or str(exc)
                print(f"wordfreq: cannot read {path}: {reason}", file=sys.stderr)
                return 2
    else:
        texts = [sys.stdin.read()]
    counts = count_texts(texts)
    for line in top_lines(counts, args.top):
        print(line)
    return 0


def _read_file(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()
