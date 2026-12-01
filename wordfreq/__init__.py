"""wordfreq: print the most frequent words in text files.

The tool is run as `python3 -m wordfreq FILE... [--top N]`. A word is a
case-insensitive run of letters, digits and apostrophes; counts are printed
one per line as '<count> <word>', highest count first, ties alphabetical.
"""

from __future__ import annotations

import argparse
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
        description="Print the most frequent words in FILE(s).",
    )
    parser.add_argument("files", nargs="*", metavar="FILE", help="files to read")
    parser.add_argument(
        "--top",
        type=int,
        default=10,
        metavar="N",
        help="print the N most frequent words (default 10)",
    )
    args = parser.parse_args(argv)
    if not args.files:
        # E1-S-2 replaces this with reading standard input.
        parser.error("no input files given")
    counts = count_texts(_read(args.files))
    for line in top_lines(counts, args.top):
        print(line)
    return 0


def _read(paths: list[str]) -> Iterable[str]:
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            yield fh.read()
