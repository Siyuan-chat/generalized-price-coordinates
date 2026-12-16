#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
for n in I II III IV V; do
  out=$(mktemp -d "build/$n.XXXXXXXX")
  tectonic --reruns 3 --keep-logs --outdir "$out" "papers/$n/paper.tex"
  if grep -Ei 'Warning:|Missing character|Overfull|undefined references' "$out/paper.log"; then exit 1; fi
  mkdir -p "build/$n"
  cp "$out/paper.pdf" "build/$n/paper.pdf"
done
