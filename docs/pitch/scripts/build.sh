#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
for deck in master investor; do
  if [[ "${LATEX_ENGINE:-xelatex}" == tectonic ]]; then
    tectonic -X compile "$deck.tex" --outdir build --keep-logs
  else
    for pass in 1 2; do
      xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build "$deck.tex"
    done
  fi
done
"${PYTHON:-python3}" scripts/validate.py build/master.pdf 26 build/investor.pdf 12
for deck in master investor; do
  "${PYTHON:-python3}" scripts/export_markdown.py "build/$deck.pdf" "build/$deck.md"
done
