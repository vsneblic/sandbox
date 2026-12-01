#!/usr/bin/env bash
# The repository's gate, run by the pre-push hook after the kit's line: the Python tests under
# coverage, then the kit's judgement of the changed lines (`kit coverage`).
#   ./verify.sh
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
fi
.venv/bin/python -m pip install -q --disable-pip-version-check -r requirements-dev.txt

if ! compgen -G "tests/test_*.py" >/dev/null; then
  echo "verify: no tests yet; nothing to measure"
  exit 0
fi

rm -f .coverage coverage.json
.venv/bin/python -m coverage run --branch -m unittest discover -s tests -t . -v
.venv/bin/python -m coverage json -q -o coverage.json
kit="${KIT_HOME:+$KIT_HOME/bin/kit}"
[ -x "$kit" ] || kit="$HOME/.config/project-kit/bin/kit"
"$kit" coverage coverage.json
