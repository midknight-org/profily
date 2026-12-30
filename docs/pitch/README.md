# Profily investor decks

Tracking: https://github.com/imxade/profily/issues/32

- master.tex: 15 main slides + 2 appendices
- investor.tex: 12-slide concise deck (one business model slide)
- slides/: shared native LaTeX layouts and content
- theme/: Lato, 960×540 bp, dark plum, ivory, gold and green from Solly source; rounded panels
- research/: sources, market and problem inventory
- decisions/: governing brief
- scripts/: build and PDF checks

Build in this directory with `bash scripts/build.sh` (XeLaTeX, Lato, TikZ, geometry, hyperref, Python/PyMuPDF). Run `python3 scripts/validate.py build/master.pdf 17 build/investor.pdf 12`. PDFs in `pdfs/` are checked-in snapshots; local build outputs go to `build/`. The manual GitHub Action uploads both PDFs when runner quota is available. Existing repository scope remains unchanged.

Investor narrative draft: no approved raise, price, runway, paid user counts, pilot outcomes or team roster supplied. The market scenario is explicitly illustrative. Confirm those items before sending as a final fundraising application, and update source dates before reuse.

The local build also exports Markdown transcripts and the exact rendered workflow diagram from each freshly compiled LaTeX PDF. See [master](markdown/master.md) and [investor](markdown/investor.md). After reviewing the output, copy the corresponding files from `build/` into `pdfs/` and `markdown/`; no GitHub Actions run is required.
