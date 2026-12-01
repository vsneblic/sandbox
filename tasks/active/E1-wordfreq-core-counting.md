# wordfreq: core counting and output

- **ID:** `E1-wordfreq-core-counting`
- **Status:** `active`
- **Epic:** `E1-wordfreq`
- **Slice:** `E1-S-1`
- **Requirements:** `E1-R-1, E1-R-3`
- **Created / updated:** `2026-11-30`
- **Baseline:** `7943978`
- **Evidence log:** `E1-wordfreq-core-counting.evidence.md` (sibling file, same directory)

This file is the **hot** record: everything a resumed session needs to act,
kept to about 200 lines and rewritten in place, never appended to. The **cold**
sibling is append-only and holds the dated history.

## Outcome and acceptance

`python3 -m wordfreq FILE... [--top N]` prints the N most frequent words
across the files (default 10), one per line as `<count> <word>`, highest count
first and ties in alphabetical order; words are case-insensitive runs of
letters, digits and apostrophes. Acceptance: the E1-S-1 ledger row's criteria
(counting and ordering across files; tokenization rule; --top N with default
10), plus ./verify.sh green in the pre-push with every changed production line
covered (E1-R-3).

## Scope and non-goals

Creates `wordfreq/` (a package with `__main__.py` so `python3 -m wordfreq`
works) and `tests/test_wordfreq.py`. Non-goals (this slice): stdin input and
error handling (E1-S-2), packaging, a console script, non-UTF-8 input beyond
Python's defaults.

## Data-access contract

not applicable

## Milestones

- [x] Baseline and process checkpoint (task file, slice `active`, pushed)
- [x] Core module: tokenize, count, order, output format
- [x] Tests for counting/ordering, tokenization, --top and default
- [x] Validation and completion (verify.sh in pre-push, ledger, close)

## Current checkpoint

- **Last action:** implementation pushed (3ab4224); Completion filled; slice ready for `kit slice-assess`.
- **Last evidence:** pre-push green: 12 tests OK, `coverage: PASS - changed statements 43/43`, push ref `f4e1442..3ab4224 HEAD -> trunk`.
- **Dirty files:** none.
- **Exact next action:** run `kit slice-assess --slice E1-S-1 --base 7943978`; expect `ready-to-close` (review is batched to the epic's last slice).
- **Review brief (when human review is next):** the review of the epic's last slice (E1-S-2) covers the batch; any brief goes there.

## Task health

- **Opened:** `2026-11-30`
- **Blocked since:** `not blocked`
- **Checkpoints so far:** 3
- **Bounds:** within bounds (about 8 checkpoints, ~200 lines, ~5 agent-days).

## Evidence and decision log

In the sibling `E1-wordfreq-core-counting.evidence.md`.

## Completion

Delivered `wordfreq/__init__.py` (tokenize, count_texts, top_lines, main),
`wordfreq/__main__.py` (shim), `tests/test_wordfreq.py` (12 tests),
`tests/__init__.py`. Final gate: pre-push green on push `3ab4224` —
12 tests OK, `coverage: PASS - changed statements 43/43`. Every E1-S-1
criterion proved: counting/ordering across files (test_two_files_counted_
together), tokenization (TokenizeTest), --top and default (TopLinesTest,
MainTest), verify.sh under coverage. No follow-ups raised. E1-R-1 marked met.
