#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
compile_master() {
  if [[ "${LATEX_ENGINE:-xelatex}" == tectonic ]]; then
    tectonic -X compile master.tex --outdir build --keep-logs
  else
    for pass in 1 2; do
      xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build master.tex
    done
  fi
}
compile_master
master_count=$(grep -Fc '\input{slides/' master.tex)
"${PYTHON:-python3}" scripts/validate.py build/master.pdf "$master_count"
"${PYTHON:-python3}" scripts/export_markdown.py build/master.pdf build/master.md

"${PYTHON:-python3}" scripts/package_overleaf.py --output build/profily-overleaf.zip

rm -rf build/overleaf && mkdir -p build/overleaf
"${PYTHON:-python3}" -m zipfile -e build/profily-overleaf.zip build/overleaf

overleaf_tmp=$(mktemp -d)
trap 'rm -rf "$overleaf_tmp"' EXIT
"${PYTHON:-python3}" -m zipfile -e build/profily-overleaf.zip "$overleaf_tmp"
mkdir -p "$overleaf_tmp/build"
(cd "$overleaf_tmp" && compile_master)
"${PYTHON:-python3}" scripts/validate.py "$overleaf_tmp/build/master.pdf" "$master_count"

# Verify the source ZIP compiles to the same visual presentation.
"${PYTHON:-python3}" - build/master.pdf "$overleaf_tmp/build/master.pdf" <<'CHECK'
import sys
import pymupdf
with pymupdf.open(sys.argv[1]) as repository, pymupdf.open(sys.argv[2]) as archive:
    assert len(repository) == len(archive)
    for i, (left, right) in enumerate(zip(repository, archive), 1):
        assert left.get_pixmap().samples == right.get_pixmap().samples, f"Archive slide {i} differs"
print("Overleaf archive: every rendered slide matches the master PDF")
CHECK

