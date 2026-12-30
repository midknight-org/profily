"""Export the actual typeset LaTeX decks as GitHub-readable Markdown.

The PDF is the intermediate result from the same LaTeX build. Text is kept in
source/rendering order, grouped by slide. The workflow image is the exact
rendered page, preserving connectors that a text transcript cannot express.
"""
import argparse
from pathlib import Path
try:
    import pymupdf as fitz
except ImportError:
    import fitz

def export(pdf, output):
    output.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf)
    rows = [f"# Profily {pdf.stem} deck", "",
            "Generated from the compiled LaTeX source. The PDF remains the visual presentation.", ""]
    found = 0
    for index, page in enumerate(doc, 1):
        title_parts = []
        body = []
        footnotes = []
        for block in page.get_text("dict")["blocks"]:
            if block["type"] != 0:
                continue
            content = []
            for line in block["lines"]:
                value = "".join(span["text"] for span in line["spans"]).strip()
                if not value:
                    continue
                x0, y0, _, _ = line["bbox"]
                if index == 1:
                    if x0 < 100 and 90 <= y0 < 225:
                        title_parts.append(value)
                    else:
                        content.append(value)
                elif 45 <= y0 < 100:
                    title_parts.append(value)
                elif y0 >= 500:
                    if not (x0 >= 890 and value == str(index)):
                        footnotes.append(value)
                elif y0 >= 110:
                    content.append(value)
            if content:
                body.append(" ".join(content))
        title = " ".join(title_parts)
        assert title, f"{pdf}: title not found for slide {index}"
        rows.extend([f"## {index}. {title}", ""])
        for value in body:
            rows.extend([value, ""])
        for value in footnotes:
            rows.extend([f"*{value}*", ""])
        if title == "One profile powers both sides":
            found += 1
            image = output.with_name(output.stem + "-workflow.png")
            page.get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False).save(image)
            rows.extend([f"![Shared matching workflow rendered from LaTeX]({image.name})", ""])
    assert found == 1, f"{pdf}: missing workflow slide"
    output.write_text("\n".join(rows), encoding="utf-8")
    print(f"{output}: {len(doc)} slides exported from {pdf}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    export(args.pdf, args.output)
