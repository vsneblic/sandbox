# Evidence and decision log — E1-wordfreq-core-counting

Append-only, dated, sanitised.

- 2026-11-30 — Task opened for E1-S-1 at baseline `7943978`. Implementation choices made without asking: (a) package layout — a `wordfreq/` package with `__main__.py` so `python3 -m wordfreq` resolves, logic in `__init__.py` kept importable by tests; (b) tokenization via one regex `[A-Za-z0-9']+`-equivalent on Unicode (runs of letters, digits, apostrophes), lowercased for counting; (c) ordering by `(-count, word)` tuple sort, which gives highest-first with alphabetical ties directly; (d) tests use `unittest` under `tests/` per AGENTS.md, calling the module functions (lowest level) rather than spawning subprocesses, since the CLI shell is thin and E1-S-2 tests the process-level behaviour.
