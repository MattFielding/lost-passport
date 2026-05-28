---
type: MOC
tags: [moc, home]
---

# 🗺️ Vault map

Start here.

## The pipeline

1. **Source** → [[01_Source]] (the original PDF, never edited)
2. **Extracted** → [[02_Extracted/raw_text]] · `02_Extracted/structure.json` · `02_Extracted/pages/`
3. **Analysis**
   - 🧭 [[blueprint]] — reconstructed service blueprint (the keystone)
   - 👤 [[03_Analysis/02_Personas/_index]] — three proto-personas
   - 🛤️ [[03_Analysis/03_JourneyMap/journey-map]]
   - 🔥 [[03_Analysis/04_PainPoints/_index]] — 15 pain points, ranked
   - 💡 [[03_Analysis/05_Opportunities/_index]] — 8 "how might we…" reframes
4. **Synthesis** → [[04_Synthesis/synthesis]] — themes, problem statement, riskiest assumptions
5. **Lean UX Canvas** → [[05_LeanUXCanvas/lean-ux-canvas]]
6. **Plan** → [[06_Plan/plan]] · [[06_Plan/experiment-backlog]]
7. **Decisions** → [[07_Decisions]] (ADRs)

## How to re-run

```bash
python3 _templates/extract_pdf.py "01_Source/<file>.pdf" 02_Extracted
```

## Templates

- [[_templates/analysis-note]]
- [[_templates/pain-point]]
- [[_templates/opportunity]]
- [[_templates/persona]]
- [[_templates/experiment]]
- [[_templates/adr]]

