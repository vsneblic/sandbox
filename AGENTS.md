# Agent instructions

Project kit: this repository follows `~/.config/project-kit/AGENTS.md` (Claude Code imports it from CLAUDE.md; any other harness reads it before starting).

## Project scope

A personal sandbox for small experiments. It is also where the household proves that an agent
harness can run project-kit delivery end to end (ai-mac-studio epic E3).

- Python 3, standard library only at run time. Tests use `unittest` under `tests/`, named
  `test_*.py`; a `tests/` directory carries an `__init__.py`, or unittest discovery refuses it
  (start directory not importable, Python 3.15).
- The gate is `./verify.sh` (tests under coverage, then `kit coverage`); the pre-push hook runs
  it after the kit's line. Never bypass it.
- No secrets, ever.
