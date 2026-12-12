#!/bin/sh
# Builds the fixture's history: a v2.2 tag, two later commits on main,
# and a feature branch with one unmerged commit, checked out.
set -e
export GIT_AUTHOR_NAME=fixture GIT_AUTHOR_EMAIL=fixture@example.com
export GIT_COMMITTER_NAME=fixture GIT_COMMITTER_EMAIL=fixture@example.com
cd /app
mv stages /tmp/stages
git init -q -b main
git add README.md pyproject.toml src tests
git commit -qm "feat: total CSV expense files"
git tag v2.2
git add docs
git commit -qm "docs: export spec draft and migration notes"
sed -i 's/if not any(row.values()):/if not row or not any(v.strip() for v in row.values() if v):/' src/ledger/parser.py
git commit -qam "fix: skip blank and whitespace-only lines"
git switch -qc feature/monthly-summary
cp /tmp/stages/monthly.py src/ledger/monthly.py
git add src/ledger/monthly.py
git commit -qm "feat: monthly summary"
rm -r /tmp/stages
