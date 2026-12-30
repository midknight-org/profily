# Collaborate on the Profily pitch in Overleaf

1. Download `overleaf/profily-overleaf.zip` from this repository (or the `profily-overleaf` artifact from the `Profily pitch PDFs` GitHub Actions run, which downloads as `profily-overleaf.zip`).
2. In Overleaf choose **New Project → Upload Project**, then select `profily-overleaf.zip` as-is (do not upload `profily-pitch-pdfs.zip`).
3. In **Settings → Compiler** select **XeLaTeX**. Set **Main document** to `investor.tex` (concise deck) or `master.tex` (complete deck). Both live at the project root.
4. Click Recompile; invite collaborators through Overleaf's Share menu.

Both entry points reuse the same `slides/*.tex` and `theme/theme.tex`. Edit a shared slide once and the change appears in both decks wherever included. The bundled Lato fonts include their OFL license; no font installation or shell escape is needed. Overleaf handles compilation and PDF preview directly. Return changes to the repository by downloading the source and merging modified files into `docs/pitch/`.

The ZIP includes only presentation source, its fonts and this guide. Research, private decisions, issue references, rendered PDFs and build files stay in the repository. Do not upload the entire repository ZIP.
 
Repository maintainers: regenerate the source ZIP using `python3 scripts/package_overleaf.py` after editing. Running `bash scripts/build.sh` (and the `Profily pitch PDFs` GitHub Actions workflow) also generates and compile-verifies `build/profily-overleaf.zip` cleanly from an extracted archive root.
