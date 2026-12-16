#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ${1:-} == --cache ]]; then
  # Request only the imports shared by the manuscript modules.
  modules=$(awk '/^import Mathlib[.]/ {print $2}' GPC/Base.lean)
  lake exe cache get $modules
elif [[ $# -ne 0 ]]; then
  echo 'Usage: bash check.sh [--cache]' >&2
  exit 2
fi
lake build
lake env python3 audit.py
