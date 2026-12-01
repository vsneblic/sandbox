# Evidence and decision log — E1-wordfreq-stdin-errors

Append-only, dated, sanitised.

- 2026-11-30 — Task opened for E1-S-2 at baseline `8a701e2` (E1-S-1 closed at `8a701e2`). Implementation choices made without asking: (a) stdin read via `sys.stdin.read()` (text mode, UTF-8 per Python defaults — the epic's prose half puts non-UTF-8 handling out of scope); (b) unreadable files caught as `OSError` around the per-file read, printing `wordfreq: cannot read <path>: <reason>` — one line, names the file, on stderr — and exiting 2 after skipping the file; (c) `--top` positivity enforced in main after argparse's integer conversion (`--top 0`, negatives, and non-integers like `abc` all exit 2 via a usage error), because argparse alone cannot express "positive"; (d) the E1-S-1 interim test test_no_files_is_a_usage_error_exit_2 is replaced by a stdin test (the behaviour it pinned is gone by design).
- 2026-11-30 — Implemented: main() reads sys.stdin when no FILE (sys.stdin.read(), text mode UTF-8 per defaults); per-file OSError prints one line 'wordfreq: cannot read <path>: <reason>' to stderr and returns 2; --top positivity checked after argparse's int conversion (0/negative → parser.error exit 2; non-integer → argparse's own exit 2). Replaced the E1-S-1 interim test test_no_files_is_a_usage_error_exit_2 with test_no_files_reads_standard_input and test_stdin_matches_file_counting_and_ordering; added unreadable-file and three --top usage-error tests, and the module entry point still covered via runpy. contextlib has no redirect_stdin in Python 3.15 — used unittest.mock.patch on sys.stdin. Focused run: 17 tests OK; smoke-checked a piped run (exit 0, correct counts) and a missing file (one stderr line naming it, exit 2).
- 2026-11-30 — Review round 1 (range 8048192..c59d15e, one fresh reviewer): 0 high, 0 medium, 2 low; no high or medium open, review done. Dispositions: (1) low, tests/test_wordfreq.py:46 TopLinesTest.test_default_top_is_ten never exercised a default and duplicated test_top_limits_output's truncation proof while the argparse default is covered by MainTest.test_default_top_is_ten — fixed by deleting the redundant test (testing-first: delete the lower-value duplicate; no assertion weakened that was not already asserted at the right level). (2) low, tests/test_wordfreq.py:103 the unreadable-file test leaked a temp directory per run (bare tempfile.mkdtemp) — fixed with a TemporaryDirectory context. No test assertion removed or weakened beyond the declared deletion in (1).

## Timeline at close

`kit timeline show E1-S-2` as `kit slice-close` found it at 2026-12-01T06:52:38Z, before it recorded the slice's `end` (the last phase runs to the close), then the hand-back tokens given to the close (E74-S-3; the balance is printed by the close once its `end` is written):

```text
kit timeline: E1-S-2: 3 boundaries in kit-timings.jsonl
phase       start                  duration  share    tokens*
review-1    2026-12-01T06:42:57Z      7m30s    77%    unknown
push        2026-12-01T06:50:27Z      15.0s     3%    unknown  (derived)
review-2    2026-12-01T06:50:42Z      1m56s    20%    unknown  (open, to now)
by phase: review-1 7m30s, review-2 1m56s, push 15.0s
backfilled: none
derived (recorded by the kit, not typed): push@2026-12-01T06:50:27Z
corrections: none
not marked: orient, end
wall clock 9m41s (open); active 9m41s; idle after an end 0.00s; hand-back tokens unknown
* tokens: the whole run of the subagent that handed back as this phase ended, which may span earlier phases (an implementer's covers orient to push); not this phase's own cost
hand-back tokens given to this close: missing (no --tokens given; not zero)
```
- 2026-12-01 — Deep review (one fresh reviewer, range 8048192..2318900): one low finding, stale unqualified test count in the archived task record — fixed by qualifying it (17 at the gate on 8a77dd4, 16 after review round 1's deletion). Everything else clean (docs drift, suite health, dependencies, usage/time). Lesson L-1-22b3 triaged: lasting knowledge, resolved into AGENTS.md tests line.
