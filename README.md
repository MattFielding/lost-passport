# Lost Passport — Service Design Workspace

An Obsidian-style vault for analysing the **"Apply for a Replacement Travel Document"** service blueprint and arriving at a Lean UX Canvas + forward plan.

## Folder structure

| Folder | Purpose |
|---|---|
| `00_Inbox/` | Capture-anything scratch. Triage from here. |
| `01_Source/` | Original immutable source material (the PDF). |
| `02_Extracted/` | Machine-extracted text/structure from sources. |
| `03_Analysis/` | Step-by-step analysis notes. |
| `03_Analysis/01_Blueprint/` | Reconstructed service blueprint (stages, actions, touchpoints, backstage). |
| `03_Analysis/02_Personas/` | Who is affected, in what state, with what needs. |
| `03_Analysis/03_JourneyMap/` | The user's journey, emotions, moments of truth. |
| `03_Analysis/04_PainPoints/` | Verbatim pain points + severity / frequency. |
| `03_Analysis/05_Opportunities/` | "How might we…" reframes + idea backlog. |
| `04_Synthesis/` | Themes, problem statement, riskiest assumptions. |
| `05_LeanUXCanvas/` | The Lean UX Canvas itself. |
| `06_Plan/` | Forward plan: experiments, roadmap, next actions. |
| `07_Decisions/` | ADR-style decision log. |
| `08_Archive/` | Superseded notes kept for traceability. |
| `_templates/` | Note templates + extraction scripts. |
| `_attachments/` | Images / diagrams referenced by notes. |

## Process pipeline

```
01_Source (PDF)
   │  python3 _templates/extract_pdf.py 01_Source/<file>.pdf 02_Extracted
   ▼
02_Extracted (raw_text.txt, structure.json, pages/)
   ▼
03_Analysis/01_Blueprint        ← reconstruct the 5-stage blueprint as structured notes
03_Analysis/02_Personas         ← derive personas from "Context" + user actions
03_Analysis/03_JourneyMap       ← emotional + action journey across the 5 stages
03_Analysis/04_PainPoints       ← extract + rate pain points (severity × frequency × evidence)
03_Analysis/05_Opportunities    ← reframe each pain point as "How might we…" + ideas
   ▼
04_Synthesis                    ← cluster themes, write problem statement, list riskiest assumptions
   ▼
05_LeanUXCanvas                 ← fill the 8 boxes of Jeff Gothelf's Lean UX Canvas
   ▼
06_Plan                         ← experiment backlog, next 2 weeks, success metrics
```

## How to work in here

1. New raw thought → drop in `00_Inbox/` then move/rename when triaged.
2. Each analysis note is a single concern with frontmatter (`status`, `tags`, `links`).
3. Link aggressively with `[[wiki links]]` — this vault is Obsidian-compatible.
4. When a note is superseded, move it to `08_Archive/` rather than deleting.
5. Decisions that close off options → log in `07_Decisions/` as ADRs.

## Re-running extraction

```bash
python3 _templates/extract_pdf.py "01_Source/Apply for a Replacement Travel Document.pdf" 02_Extracted
```

Requires `pypdf` (already available on this machine).

