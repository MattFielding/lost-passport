#!/usr/bin/env python3
"""
Extract text + basic structure (pages, headings, form fields if any) from a PDF.
Outputs:
  - raw_text.txt          : full text, page-delimited
  - pages/page_NN.md      : one markdown file per page
  - structure.json        : page count, char counts, detected headings, form fields
"""
import sys, os, json, re
from pathlib import Path
from pypdf import PdfReader

def extract(pdf_path: Path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "pages").mkdir(exist_ok=True)
    reader = PdfReader(str(pdf_path))

    all_text_parts = []
    structure = {
        "source": pdf_path.name,
        "page_count": len(reader.pages),
        "pages": [],
        "form_fields": [],
        "headings": [],
    }

    # form fields (AcroForm)
    try:
        fields = reader.get_form_text_fields() or {}
        structure["form_fields"] = sorted(fields.keys())
    except Exception as e:
        structure["form_fields_error"] = str(e)

    heading_re = re.compile(r"^(?:[A-Z][A-Z0-9 \-/&,]{3,}|(?:\d+\.)+\s+.+|Section\s+\d+.*|Part\s+\w+.*)$")

    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as e:
            text = f"[extract error: {e}]"

        all_text_parts.append(f"\n\n===== PAGE {i} =====\n\n{text}")

        page_md = out_dir / "pages" / f"page_{i:02d}.md"
        page_md.write_text(f"# Page {i}\n\n```\n{text}\n```\n", encoding="utf-8")

        page_headings = [ln.strip() for ln in text.splitlines() if ln.strip() and heading_re.match(ln.strip())]
        structure["pages"].append({"page": i, "chars": len(text), "headings": page_headings[:20]})
        structure["headings"].extend([{"page": i, "text": h} for h in page_headings])

    (out_dir / "raw_text.txt").write_text("".join(all_text_parts), encoding="utf-8")
    (out_dir / "structure.json").write_text(json.dumps(structure, indent=2), encoding="utf-8")
    print(f"Extracted {structure['page_count']} pages -> {out_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: extract_pdf.py <input.pdf> <output_dir>")
        sys.exit(1)
    extract(Path(sys.argv[1]), Path(sys.argv[2]))

