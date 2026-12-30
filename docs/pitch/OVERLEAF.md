# Collaborate on the Profily pitch in Overleaf

1. Download the [source ZIP](https://github.com/midknight-org/profily/raw/refs/heads/main/docs/pitch/overleaf/profily-overleaf.zip), or the `profily-overleaf` artifact from the **Profily pitch PDF** workflow. The archive contains the project at its root. Do not upload the separate PDF artifact.
2. In Overleaf choose **New Project → Upload Project**, then select `profily-overleaf.zip` as-is.
3. In **Settings → Compiler**, select **XeLaTeX** and set **Main document** to `master.tex`.
4. Click Recompile, then invite collaborators through Overleaf's Share menu.

`master.tex` is the only entry point (16 pages). Edit individual `slides/*.tex` files for content and `theme/theme.tex` for styling. Bundled Lato fonts include their OFL license. No font installation or shell escape is needed.

The ZIP includes only presentation source, fonts and this guide. Internal research, decisions, rendered PDFs and build files remain in the repository. Download the revised source from Overleaf and merge changed files into `docs/pitch/` to return edits to the repository.

Maintainers: run `python3 scripts/package_overleaf.py` to regenerate the archive, or `bash scripts/build.sh` to compile, validate and export all master artifacts and compile-check the extracted source ZIP.


