#!/usr/bin/env bash
# Find the project memory for the current directory and print where it is,
# followed by its entry point, so one call gives an agent everything it needs to start.
#
# Resolution order:
#   1. $PROJECT_MEMORY_FILE, if set
#   2. the nearest .agents/project-memory.json, walking up from $PWD
# There is no global fallback on purpose: a session outside any project must find no memory.
#
# Config format (paths may be relative to the config file's folder):
#   { "root": "../project-memory", "entrypoint": "README.md" }
# "entrypoint" is optional and defaults to README.md.
#
# Exit codes: 0 found, 1 no memory configured, 2 config broken.
set -euo pipefail

find_config() {
  if [[ -n "${PROJECT_MEMORY_FILE:-}" ]]; then
    printf '%s\n' "$PROJECT_MEMORY_FILE"
    return 0
  fi
  local dir="$PWD"
  while :; do
    if [[ -f "$dir/.agents/project-memory.json" ]]; then
      printf '%s\n' "$dir/.agents/project-memory.json"
      return 0
    fi
    [[ "$dir" == "/" ]] && return 1
    dir="$(dirname "$dir")"
  done
}

if ! config="$(find_config)"; then
  echo "No project memory configured for $PWD." >&2
  echo "Looked for \$PROJECT_MEMORY_FILE and .agents/project-memory.json in this folder and its parents." >&2
  exit 1
fi

if [[ ! -f "$config" ]]; then
  echo "Config not found: $config" >&2
  exit 2
fi

# Prints two lines: the absolute root and the absolute entry point.
if ! resolved="$(python3 -I - "$config" <<'PY'
import json, os, sys
path = os.path.abspath(sys.argv[1])
try:
    with open(path) as f:
        cfg = json.load(f)
except (OSError, ValueError) as e:
    sys.exit(f"Cannot read {path}: {e}")
if not isinstance(cfg, dict) or not isinstance(cfg.get("root"), str):
    sys.exit(f'{path} needs a "root" string')
base = os.path.dirname(path)
root = os.path.normpath(os.path.join(base, os.path.expanduser(cfg["root"])))
entry = os.path.join(root, cfg.get("entrypoint", "README.md"))
print(root)
print(entry)
PY
)"; then
  exit 2
fi

root="$(sed -n 1p <<<"$resolved")"
entry="$(sed -n 2p <<<"$resolved")"

echo "config: $config"
echo "root: $root"
echo "entrypoint: $entry"

if [[ ! -d "$root" ]]; then
  echo "Memory root does not exist: $root" >&2
  exit 2
fi

if git -C "$root" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "git: branch $(git -C "$root" branch --show-current)"
else
  echo "git: no"
fi

if [[ ! -f "$entry" ]]; then
  echo "Entry point does not exist: $entry" >&2
  exit 2
fi

echo "--- $entry ---"
cat "$entry"
