# wordfreq: word-frequency command line tool

- **Epic:** `E1-wordfreq`
- **Prose:** [`E1-wordfreq.md`](E1-wordfreq.md)
- **Status:** `drafting` (stub, created by `kit raise`, no scoping conversation yet)
- **Next slice:** scoping conversation
- **Blocked on:** household
- **Depends on:** none recorded
- **Created / updated:** 2026-11-30

## Requirements

| ID | Requirement | Status |
|---|---|---|
| E1-R-1 | python3 -m wordfreq FILE... [--top N] prints the N most frequent words across the files (default 10), one per line as '<count> <word>', highest count first and ties in alphabetical order; words are case-insensitive runs of letters, digits and apostrophes. *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` |
| E1-R-2 | With no FILE it reads standard input. A file that cannot be read prints one line naming it on standard error and exits 2; --top must be a positive integer (else a usage error, exit 2). *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` |
| E1-R-3 | The behaviour is proved by unittest tests under tests/, run by ./verify.sh in the pre-push, with every changed production line covered. *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` |

## Slices

| # | Slice | Requirements | Status |
|---|---|---|---|

## Review items

| id | slice | item | where | how | state | note | dated |
|---|---|---|---|---|---|---|---|

## Open questions

| Q | Question | Blocks | Answered |
|---|---|---|---|
