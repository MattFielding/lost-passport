#!/usr/bin/env python3
"""Extract page text from the source PDF into the process folders."""

from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "00-source" / "Apply for a Replacement Travel Document.pdf"
RAW_DIR = ROOT / "01-extract-blueprint" / "raw"
COMBINED = ROOT / "01-extract-blueprint" / "extracted-text.md"


def normalise(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.splitlines()).strip()


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(SOURCE))
    sections = ["# Extracted PDF Text", ""]

    for index, page in enumerate(reader.pages, start=1):
        text = normalise(page.extract_text() or "")
        (RAW_DIR / f"page-{index:02}.txt").write_text(text + "\n", encoding="utf-8")
        sections.extend([f"## Page {index}", "", text or "_No extractable text._", ""])

    COMBINED.write_text("\n".join(sections).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
