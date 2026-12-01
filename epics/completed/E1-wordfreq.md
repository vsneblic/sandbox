> Archived. Not current state. Current facts: none recorded in this repository

# wordfreq: word-frequency command line tool

The prose half of [`E1-wordfreq.ledger.md`](E1-wordfreq.ledger.md): the ledger holds every table, this file the reasoning.

## Why

A deliberately small, real epic for proving that a local-model agent session (OpenCode with
GLM on sneblici-ai, ai-mac-studio epic E3) can run project-kit delivery end to end: slices,
task files, implementation, the pre-push gate, a subagent review and the slice close.

## Interview

Scoped by the household's agent for ai-mac-studio E3 on 2026-11-30 (the household asked for a
proof run and left its content to the agent). Requirements E1-R-1 to E1-R-3 are the whole
scope; the conversation is closed. Implementation choices are the implementing agent's.

Out of scope: packaging, installing a console script, non-UTF-8 input handling beyond Python's
defaults.

## Deep review

2026-12-01, before close. One fresh reviewer covered the epic's whole range (8048192..2318900):
architecture and docs drift (ledger, prose, both archived task records, README against the code —
all agree, cross-references resolve), suite health (16 tests, 0.003s, nothing slow or flaky),
dependency and security posture (stdlib-only runtime untouched, pinned coverage==7.18.0, pip-audit
0 findings at every push), and usage/time (E1-S-1 6s batched; E1-S-2 9m46s, two review rounds —
proportionate; hand-back tokens missing, right for inline slices). It raised one low finding: a
stale unqualified test count in the archived E1-S-2 task record (17 at the slice's gate, 16 after
review round 1 deleted one redundant test) — fixed in the record rather than declined, since the
qualification costs one line. No slice and no question came out of it. Lessons triage: L-1-22b3
(tests/__init__.py needed for unittest discovery) resolved into the repository's AGENTS.md tests
line as lasting knowledge; nothing left open.
