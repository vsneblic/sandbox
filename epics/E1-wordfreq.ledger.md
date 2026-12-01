# wordfreq: word-frequency command line tool

- **Epic:** `E1-wordfreq`
- **Prose:** [`E1-wordfreq.md`](E1-wordfreq.md)
- **Status:** `in progress` (scoped 2026-11-30; the household's word the same day: the scoping conversation is closed, E1-R-1 to E1-R-3 and the prose half are the whole scope — cut the slices and run)
- **Next slice:** E1-S-1
- **Blocked on:** none
- **Depends on:** none recorded
- **Created / updated:** 2026-11-30

## Requirements

| ID | Requirement | Status |
|---|---|---|
| E1-R-1 | python3 -m wordfreq FILE... [--top N] prints the N most frequent words across the files (default 10), one per line as '<count> <word>', highest count first and ties in alphabetical order; words are case-insensitive runs of letters, digits and apostrophes. *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` (served by E1-S-1) |
| E1-R-2 | With no FILE it reads standard input. A file that cannot be read prints one line naming it on standard error and exits 2; --top must be a positive integer (else a usage error, exit 2). *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` (served by E1-S-2) |
| E1-R-3 | The behaviour is proved by unittest tests under tests/, run by ./verify.sh in the pre-push, with every changed production line covered. *(raised by E3-local-agent-sessions, 2026-11-30)* | `open` (served by E1-S-1, E1-S-2) |

## Slices

| # | Slice | Requirements | Status |
|---|---|---|---|
| 1 | E1-S-1 Core wordfreq module: python3 -m wordfreq FILE... [--top N] tokenizes (case-insensitive runs of letters, digits and apostrophes), counts words across all files, and prints the N most frequent one per line as '<count> <word>', highest count first, ties alphabetical, default N=10, with unittest tests covering the changed production lines. Criteria: (1) Running python3 -m wordfreq on two or more sample files prints one '<count> <word>' line per word, highest count first and ties in alphabetical order; (2) Tokenization treats words case-insensitively and as runs of letters, digits and apostrophes, proved by a focused unit test; (3) --top N limits the output to N lines and omitting it defaults to 10, proved by tests; (4) ./verify.sh passes in the pre-push with every changed production line covered. | E1-R-1 | `active` (task `tasks/active/E1-wordfreq-core-counting.md`) |
| E1-S-1 | Core wordfreq module: python3 -m wordfreq FILE... [--top N] tokenizes (case-insensitive runs of letters, digits and apostrophes), counts words across all files, and prints the N most frequent one per line as '<count> <word>', highest count first, ties alphabetical, default N=10, with unittest tests covering the changed production lines Criteria: (1) Running python3 -m wordfreq on two or more sample files prints one '<count> <word>' line per word, highest count first and ties in alphabetical order; (2) Tokenization treats words case-insensitively and as runs of letters, digits and apostrophes, proved by a focused unit test; (3) --top N limits the output to N lines and omitting it defaults to 10, proved by tests; (4) ./verify.sh passes in the pre-push with every changed production line covered. *(raised by E1-wordfreq, 2026-11-30)* | E1-R-1 | `open` |
| E1-S-2 | Input and error handling: with no FILE the tool reads standard input; a file that cannot be read prints one line naming it on standard error and exits 2; a --top that is not a positive integer is a usage error exiting 2; unittest tests cover the changed production lines Criteria: (1) Piping text into python3 -m wordfreq with no FILE produces the same counting and ordering as reading a file; (2) An unreadable file makes the tool print exactly one line naming it on standard error and exit 2, proved by a test; (3) A --top that is not a positive integer (0, -1, 'abc') is a usage error exiting 2, proved by a test; (4) ./verify.sh passes in the pre-push with every changed production line covered. *(raised by E1-wordfreq, 2026-11-30)* | E1-R-2, E1-R-3 | `open` |

## Review items

| id | slice | item | where | how | state | note | dated |
|---|---|---|---|---|---|---|---|

## Open questions

| Q | Question | Blocks | Answered |
|---|---|---|---|
