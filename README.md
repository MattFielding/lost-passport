# Lost Passport Service Blueprint

Process repo for turning the replacement travel document PDF into structured service evidence, analysis, a Lean UX canvas, and a delivery plan.

## Folder Flow

1. `00-source/` - original source material.
2. `01-extract-blueprint/` - extracted text and cleaned blueprint data.
3. `02-service-map/` - stage-by-stage service map and actors.
4. `03-pain-points/` - prioritised pain points and signals.
5. `04-opportunities/` - opportunity areas and hypotheses.
6. `05-experiments/` - riskiest assumptions and test backlog.
7. `06-lean-ux-canvas/` - distilled Lean UX canvas.
8. `07-forward-plan/` - next steps, decisions, and delivery plan.
9. `90-templates/` - reusable prompts and working templates.

## Run Extraction

```bash
python3 scripts/extract_pdf_text.py
```

The script writes page text into `01-extract-blueprint/raw/` and a combined file at `01-extract-blueprint/extracted-text.md`.

## Working Rule

Keep each stage traceable back to the source. When an insight is inferred rather than directly stated in the PDF, mark it as an inference.
