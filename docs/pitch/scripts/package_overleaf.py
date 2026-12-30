#!/usr/bin/env python3
"""Package and verify editable master-deck sources at the root of an Overleaf project."""
import argparse
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "overleaf" / "profily-overleaf.zip"
INPUT_RE = re.compile(r"\\input\{([^}]+)\}")
FONT_EXTS = (".ttf", ".otf")


def collect_files(root: Path) -> list[Path]:
    files = [root / "master.tex", root / "OVERLEAF.md"]
    files += sorted((root / "slides").glob("*.tex"))
    files += sorted((root / "theme").glob("*.tex"))
    files += sorted((root / "theme" / "fonts").glob("*"))
    return files


def verify_archive(archive_path: Path, root: Path) -> None:
    with ZipFile(archive_path, "r") as zf:
        entries = set(zf.namelist())
    assert entries == {p.relative_to(root).as_posix() for p in collect_files(root)}, "Unexpected or missing archive entries"
    for tex_name in ("master.tex", "theme/theme.tex"):
        assert tex_name in entries, f"Missing {tex_name} in {archive_path}"
        content = (root / tex_name).read_text(encoding="utf-8")
        for target in INPUT_RE.findall(content):
            assert target in entries, f"{tex_name} references missing archive entry: {target}"
    assert any(e.startswith("theme/fonts/") and e.endswith(FONT_EXTS) for e in entries), (
        f"Missing bundled font files in {archive_path}"
    )


def build_archive(output: Path, root: Path = ROOT) -> Path:
    files = collect_files(root)
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w") as archive:
        for path in files:
            if not path.is_file():
                raise FileNotFoundError(path)
            info = ZipInfo(path.relative_to(root).as_posix(), (1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    verify_archive(output, root)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    out = args.output if args.output.is_absolute() else Path.cwd() / args.output
    print(build_archive(out))
