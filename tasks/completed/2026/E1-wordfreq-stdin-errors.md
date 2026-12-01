# wordfreq: stdin input and error handling

- **ID:** `E1-wordfreq-stdin-errors`
- **Status:** `done`
- **Epic:** `E1-wordfreq`
- **Slice:** `E1-S-2`
- **Requirements:** `E1-R-2, E1-R-3`
- **Created / updated:** `2026-11-30`
- **Baseline:** `8a701e2`
- **Evidence log:** `E1-wordfreq-stdin-errors.evidence.md` (sibling file, same directory)

This file is the **hot** record: everything a resumed session needs to act,
kept to about 200 lines and rewritten in place, never appended to. The **cold**
sibling is append-only and holds the dated history.

## Outcome and acceptance

With no FILE the tool reads standard input. A file that cannot be read prints
one line naming it on standard error and exits 2. A --top that is not a
positive integer is a usage error exiting 2. Acceptance: the E1-S-2 ledger
row's criteria (stdin matches file counting; unreadable file exits 2 with one
stderr line naming it; bad --top exits 2), plus ./verify.sh green in the
pre-push with every changed production line covered (E1-R-3).

## Scope and non-goals

Changes `wordfreq/__init__.py` (main: stdin when no FILE; unreadable-file
error path; --top positivity check) and `tests/test_wordfreq.py`. Non-goals:
packaging, a console script, non-UTF-8 input beyond Python's defaults, any
change to counting or ordering (E1-S-1, closed).

## Data-access contract

not applicable

## Milestones

- [x] Baseline and process checkpoint (task file, slice `active`, pushed)
- [x] stdin when no FILE; interim parser.error removed
- [x] Unreadable file: one stderr line naming it, exit 2
- [x] --top positivity check (0, negative, non-integer usage error)
- [x] Validation and completion (verify.sh in pre-push, ledger, review, close)

## Current checkpoint

- **Last action:** implementation pushed (8a77dd4); Completion filled; slice ready for `kit slice-assess` (the epic's last slice: a review is due).
- **Last evidence:** pre-push green: 17 tests OK, `coverage: PASS - changed statements 19/19`, push ref `b03ac74..8a77dd4 HEAD -> trunk`.
- **Dirty files:** none.
- **Exact next action:** none: the slice is closed and this task is archived; nothing is left to do.
- **Review brief (when human review is next):** this is the epic's last slice, so the review ends here; a Review brief is written if review items are raised — none is expected for a CLI with no deployment environment declared.

## Task health

- **Opened:** `2026-11-30`
- **Blocked since:** `not blocked`
- **Checkpoints so far:** 3
- **Bounds:** within bounds (about 8 checkpoints, ~200 lines, ~5 agent-days).

## Evidence and decision log

In the sibling `E1-wordfreq-stdin-errors.evidence.md`.

## Completion

Delivered: `wordfreq/__init__.py` main() now reads standard input when no
FILE is given, prints one stderr line naming an unreadable file and exits 2,
and rejects a non-positive `--top` as a usage error (exit 2). 17 tests in
`tests/test_wordfreq.py` at the slice's gate on push `8a77dd4`; review
round 1 then deleted one redundant test, leaving 16. Final gate: pre-push
green on push `8a77dd4` —
17 tests OK, `coverage: PASS - changed statements 19/19`. Every E1-S-2
criterion proved (stdin parity with file counting; unreadable-file one-line
stderr exit 2; --top 0/-1/abc usage errors; verify.sh under coverage).
No follow-ups raised. E1-R-2 and E1-R-3 marked met.
