# Profily investor decks

Tracking: https://github.com/imxade/profily/issues/32

- master.tex: 15 main slides + 1 appendix
- investor.tex: 13-slide concise deck (one business model slide)
- slides/: shared native LaTeX layouts and content
- theme/: Lato, 960×540 bp, dark plum, ivory, gold and green from Solly source; rounded panels
- research/: sources, market and problem inventory
- decisions/: governing brief
- scripts/: build and PDF checks

Build in this directory with `bash scripts/build.sh` (XeLaTeX, Lato, TikZ, geometry, hyperref, Python/PyMuPDF). The build script derives page counts from the slide lists; no fixed slide limit. PDFs in `pdfs/` are checked-in snapshots; local build outputs go to `build/`. The manual GitHub Action uploads both PDFs when runner quota is available. Existing repository scope remains unchanged.

Investor narrative draft: no approved raise, price, runway, paid user counts, pilot outcomes or team roster supplied. The global market benchmark is adjacent direct recruitment agency revenue, not a measured addressable market. Hypothetical revenue scenarios and funding inputs are kept in internal research and issues, not investor slides. Validate cost, price, reachable market and commercial evidence before setting a fundraise.

The local build also exports Markdown transcripts and the exact rendered workflow diagram from each freshly compiled LaTeX PDF. See [master](markdown/master.md) and [investor](markdown/investor.md). After reviewing the output, copy the corresponding files from `build/` into `pdfs/` and `markdown/`; no GitHub Actions run is required.

## Overleaf collaboration

Download [profily-overleaf.zip](overleaf/profily-overleaf.zip) (or the `profily-overleaf` artifact from a `Profily pitch PDFs` GitHub Actions run), then upload that ZIP directly as a new Overleaf project. Set the compiler to XeLaTeX and select either root document (`investor.tex` or `master.tex`). See [OVERLEAF.md](OVERLEAF.md). The source-only package includes the shared slides, theme and bundled Lato fonts (with OFL license), without internal research or build artifacts. Regenerate it with `python3 scripts/package_overleaf.py` after changes; `bash scripts/build.sh` and the `Profily pitch PDFs` workflow also package, compile-verify, and upload the Overleaf source as a standalone `profily-overleaf` artifact (`profily-overleaf.zip` at archive root, separate from `profily-pitch-pdfs`).
