# Evidence and decision log — E1-wordfreq-core-counting

Append-only, dated, sanitised.

- 2026-11-30 — Task opened for E1-S-1 at baseline `7943978`. Implementation choices made without asking: (a) package layout — a `wordfreq/` package with `__main__.py` so `python3 -m wordfreq` resolves, logic in `__init__.py` kept importable by tests; (b) tokenization via one regex `[A-Za-z0-9']+`-equivalent on Unicode (runs of letters, digits, apostrophes), lowercased for counting; (c) ordering by `(-count, word)` tuple sort, which gives highest-first with alphabetical ties directly; (d) tests use `unittest` under `tests/` per AGENTS.md, calling the module functions (lowest level) rather than spawning subprocesses, since the CLI shell is thin and E1-S-2 tests the process-level behaviour.
- 2026-11-30 — Implemented wordfreq/__init__.py (tokenize as a literal scan for maximal runs of letters, digits and apostrophes; count_texts lowercases and counts across texts; top_lines sorts by (-count, word) and formats '<count> <word>'; main(argv) with argparse, --top default 10) and wordfreq/__main__.py (a 4-line shim calling sys.exit(main())). Tests: 11 unittest tests in tests/test_wordfreq.py, including one that executes wordfreq/__main__.py in-process via runpy so the shim's lines are measured by coverage. Added tests/__init__.py: without it 'python3 -m unittest discover -s tests -t .' refuses (start directory not importable, Python 3.15). With no FILE, main() calls parser.error (usage error, exit 2) as an interim; E1-S-2 replaces that with reading standard input. Focused run: 11 tests OK.
- 2026-11-30 — First push refused by the pre-push: kit coverage found wordfreq/__init__.py:68 (the interim parser.error on no FILE) uncovered. Added one test, test_no_files_is_a_usage_error_exit_2, which proves the usage error exits 2 — a main-path refusal worth pinning; E1-S-2 revises it when no-FILE reads standard input. Focused run: 12 tests OK.

## Timeline at close

`kit timeline show E1-S-1` as `kit slice-close` found it at 2026-12-01T06:38:22Z, before it recorded the slice's `end` (the last phase runs to the close), then the hand-back tokens given to the close (E74-S-3; the balance is printed by the close once its `end` is written):

```text
kit timeline: E1-S-1: 1 boundaries in kit-timings.jsonl
phase       start                  duration  share    tokens*
batched     2026-12-01T06:38:21Z      1.00s   100%    unknown  (open, to now)
by phase: batched 1.00s
backfilled: none
derived: none
corrections: none
not marked: orient, end
wall clock 1.00s (open); active 1.00s; idle after an end 0.00s; hand-back tokens unknown
* tokens: the whole run of the subagent that handed back as this phase ended, which may span earlier phases (an implementer's covers orient to push); not this phase's own cost
hand-back tokens given to this close: missing (no --tokens given; not zero)
```
