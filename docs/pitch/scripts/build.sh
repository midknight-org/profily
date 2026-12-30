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
master_count=$(grep -Fc '\input{slides/' master.tex)
investor_count=$(grep -Fc '\input{slides/' investor.tex)
"${PYTHON:-python3}" scripts/validate.py build/master.pdf "$master_count" build/investor.pdf "$investor_count"
for deck in master investor; do
  "${PYTHON:-python3}" scripts/export_markdown.py "build/$deck.pdf" "build/$deck.md"
done

"${PYTHON:-python3}" scripts/package_overleaf.py --output build/profily-overleaf.zip

rm -rf build/overleaf && mkdir -p build/overleaf
"${PYTHON:-python3}" -m zipfile -e build/profily-overleaf.zip build/overleaf

overleaf_tmp=$(mktemp -d)
trap 'rm -rf "$overleaf_tmp"' EXIT
"${PYTHON:-python3}" -m zipfile -e build/profily-overleaf.zip "$overleaf_tmp"
mkdir -p "$overleaf_tmp/build"
for deck in master investor; do
  if [[ "${LATEX_ENGINE:-xelatex}" == tectonic ]]; then
    (cd "$overleaf_tmp" && tectonic -X compile "$deck.tex" --outdir build --keep-logs)
  else
    for pass in 1 2; do
      (cd "$overleaf_tmp" && xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build "$deck.tex")
    done
  fi
done
"${PYTHON:-python3}" scripts/validate.py "$overleaf_tmp/build/master.pdf" "$master_count" "$overleaf_tmp/build/investor.pdf" "$investor_count"
