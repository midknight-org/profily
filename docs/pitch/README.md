# Profily investor pitch

Tracking: https://github.com/midknight-org/profily/issues/32

The 16-page master is the sole maintained pitch.

- [Master PDF](pdfs/profily-master.pdf)
- [LaTeX entry point](master.tex), with editable slide files in `slides/`
- [Markdown transcript](markdown/master.md) and [workflow diagram](markdown/master-workflow.png)
- [Overleaf source ZIP](overleaf/profily-overleaf.zip) and [import instructions](OVERLEAF.md)
- `theme/`: Lato, 960×540 bp, Solly-derived palette and rounded panels
- `research/` and `decisions/`: source evidence, problem inventory and decisions

Build in this directory with `bash scripts/build.sh` (XeLaTeX, TikZ, geometry, hyperref, Python/PyMuPDF; Lato fonts are bundled). The script renders the master, validates geometry/text, exports Markdown and the exact workflow image, builds an Overleaf ZIP and compiles it from a clean extraction to verify that all rendered pages match. The **Profily pitch PDF** workflow (manual or triggered by pitch changes) uploads the master presentation and unwrapped Overleaf project separately.

After reviewing output, update `pdfs/profily-master.pdf`, `markdown/master.md`, `markdown/master-workflow.png` and `overleaf/profily-overleaf.zip` from the corresponding files in `build/`. No hosted Actions run is required for local compilation.

This presentation describes the structured-hiring investment vision, not currently deployed features. The separate accepted outreach-first public release remains unchanged. No approved raise, price, runway, paying user count or pilot outcome has been supplied. The global software estimates and direct-recruitment placement benchmark are category and adjacent-market evidence, not Profily’s measured addressable market. Validate cost, price, reachable market and commercial evidence before setting a fundraise.

The earlier concise deck is superseded; its history remains available in Git.


