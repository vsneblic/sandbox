# Evidence and decision log — E1-wordfreq-stdin-errors

Append-only, dated, sanitised.

- 2026-11-30 — Task opened for E1-S-2 at baseline `8a701e2` (E1-S-1 closed at `8a701e2`). Implementation choices made without asking: (a) stdin read via `sys.stdin.read()` (text mode, UTF-8 per Python defaults — the epic's prose half puts non-UTF-8 handling out of scope); (b) unreadable files caught as `OSError` around the per-file read, printing `wordfreq: cannot read <path>: <reason>` — one line, names the file, on stderr — and exiting 2 after skipping the file; (c) `--top` positivity enforced in main after argparse's integer conversion (`--top 0`, negatives, and non-integers like `abc` all exit 2 via a usage error), because argparse alone cannot express "positive"; (d) the E1-S-1 interim test test_no_files_is_a_usage_error_exit_2 is replaced by a stdin test (the behaviour it pinned is gone by design).
