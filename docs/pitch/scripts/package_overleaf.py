#!/usr/bin/env python3
"""Package only the editable deck sources at the root of an Overleaf project."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "overleaf" / "profily-overleaf.zip"
FILES = [ROOT / "master.tex", ROOT / "investor.tex", ROOT / "OVERLEAF.md"]
FILES += sorted((ROOT / "slides").glob("*.tex"))
FILES += sorted((ROOT / "theme").glob("*.tex"))
FILES += sorted((ROOT / "theme" / "fonts").glob("*"))
OUTPUT.parent.mkdir(exist_ok=True)
with ZipFile(OUTPUT, "w") as archive:
    for path in FILES:
        if not path.is_file():
            raise FileNotFoundError(path)
        info = ZipInfo(path.relative_to(ROOT).as_posix(), (1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        archive.writestr(info, path.read_bytes())
print(OUTPUT)
