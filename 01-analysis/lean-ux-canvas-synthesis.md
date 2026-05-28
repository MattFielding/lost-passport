---
type: lean-ux-canvas
status: synthesis-v1
canvas: "Jeff Gothelf — Lean UX Canvas (8 boxes)"
source_canvases:
  - "[[00-source/01_Lean_UX_Canvas-gemini]]"
  - "[[00-source/canvas-junie]]"
  - "[[00-source/lean-ux-canvas-copilot]]"
  - "[[00-source/lean-ux-canvas-openclaw]]"
derived_from: "[[01-analysis/canvas-comparison]]"
tags: [canvas, leanux, synthesis]
---

# Lean UX Canvas — Synthesis v1 (Apply for a Replacement Travel Document)

> A "best of" canvas merging the four AI-generated canvases (Gemini, Junie, Copilot, OpenClaw), informed by the cross-canvas comparison in [[01-analysis/canvas-comparison]]. Where the four diverged, this version takes the strongest framing and **adds the blind-spots none of them covered**: out-of-hours, user wait-costs, border downstream, equity gap, and embassy staff as users.

**Provenance key:** `[G]` Gemini · `[J]` Junie · `[C]` Copilot · `[O]` OpenClaw · `[+]` new in synthesis (not in any source canvas).

---

## 1. Business problem

The Travel Documents Service (TDS) serves ~80,000 UK citizens a year who have lost a passport abroad. The current service **generates much of its own avoidable demand** `[O]` through unclear guidance, long phone waits (165 min at summer peak), photo failures (~30% first attempt), and opaque waits. The resulting operational load is large and quantifiable: **~8,000 caseworker-hours/year on photo review and ~20,000 embassy staff-hours/year on collection re-verification** `[C]`. At the same time, **the organisation has no reliable signal on outcomes (4% survey response)**, so it cannot tell whether changes improve or harm the experience `[C]`. The reputational risk of poorly-handled cases — emotionally cold rejection letters, border-control complications, distressed citizens stranded out-of-hours — is borne by the FCDO `[C]`.

## 2. Business outcomes
*Signals that tell us the business problem is being solved.*

**Quantified targets** `[G][J]`:
- ↓ Phone wait time at peak: **165 min → <30 min** by next summer.
- ↓ Photo first-attempt rejection: **~30% → <15%**.
- ↑ Post-service feedback response rate: **4% → ≥30%**.
- ↓ Application time for non-English speakers: **71 min → ≤40 min** (closing the equity gap toward EN baseline 38 min) `[+]`.

**Directional outcomes** `[C][O]`:
- ↓ Inbound phone volume per case.
- ↓ Caseworker time spent on photo review and routine flagged-case checks.
- ↓ Embassy desk-time per collection.
- ↑ % of cases resolved without a request-for-more-info round-trip.
- ↑ Consistency / auditability of flagged-case decisions `[O]`.
- ↓ Avoidable user out-of-pocket cost during the wait (extra accommodation, translation) `[+]`.

## 3. Users & customers
*Two complementary lenses: **segments** (for experiment eligibility) and **personas** (for design empathy).* 

### Primary users — UK citizens abroad

**Segments** `[O]` — used to define experiment cohorts:
- Limited internet connectivity / mobile-only / dying battery.
- Limited English confidence / non-native speakers.
- Recent trauma or theft.
- Urgent travel (≤72h to flight).
- Remote-from-embassy (≥200 km to nearest collection point).
- Multi-applicant (family / group cases) `[+]`.

**Proto-personas** `[C]` — used for design empathy:
- [[priya-solo-backpacker]] — solo, time-pressured, phone-only.
- [[hassan-family-traveller]] — multi-applicant, distant from embassy.
- [[marta-older-traveller]] — second-language English, post-trauma.

### Secondary users — staff `[+ stronger framing]`
TDS caseworkers, phone agents, embassy desk staff, and the third-party out-of-hours contact centre. **Treated as users with their own outcomes, not as cost centres.** Their outcome: spend less time on routine verification, more on the hard cases that need judgement.

### Stakeholders
FCDO, partner agencies (police, border control), local consular partners, airlines `[O — implied]`.

## 4. User outcomes & benefits
*Verb-led, mapped to journey stage.* `[O structure + C voice]`

| Stage | What the user is trying to do | Underlying need |
|---|---|---|
| 1 Realise | **Know what to do next quickly** `[O]` | "Feel safe, fast" — feel the UK government has me, within minutes `[C]` |
| 2 Apply | **Complete the application correctly with a phone** `[O]` | Don't be asked too much, too coldly, while traumatised `[C]` |
| 3 Wait | **Understand status, timing, and next action while waiting** `[O]` | Don't pay twice — avoid extra accommodation, travel, translation `[C + new]` |
| 4 Produce | **Plan the collection trip once, with confidence** `[+ from Hassan persona]` | Trust that the document will be there when promised |
| 5 Collect & travel | **Get home without unexpected airline or border issues** `[O]` | A document that works at check-in and at the border `[C]` |

## 5. Solutions
*Ranked by impact × testability. Tagged frontstage (FS) / backstage (BS) / comms (C) / research-ops (RO) / strategic (ST).* `[C structure, includes O additions]`

| # | Solution | Type | Source |
|---|---|---|---|
| S1 | **Crisis triage / instant-acknowledgement flow** — "I've lost my passport" mobile-first landing → reference + checklist in <60s, 24/7, multilingual, with SMS/WhatsApp fallback for low connectivity | FS | C+J+O |
| S2 | **On-device photo guidance + auto-accept** for the easy majority (~70%+); humans handle only flagged photos | FS+BS | All 4 |
| S3 | **Adaptive, plain-language application** — shorter, multilingual parity, saves state locally | FS | All 4 |
| S4 | **Warm, honest comms** — rewrite top-5 emails (submission, more-info, approval, rejection, collection) + per-case status page ("pizza tracker") | C | G+J+O+C |
| S5 | **Moment-of-collection feedback capture** — replace the 7-day-later survey with an embassy-desk tablet ask + on-phone prompt | RO | C |
| S6 | **Trusted-identity handover** — QR + on-phone biometric match issued at approval, scanned at embassy desk → 60-second handover | BS | C+G (QR) |
| S7 | **Structured, explainable fraud / flagged-case checklist** — replaces "gut feeling + spreadsheets" with caseworker-assisted decision support | BS | C+O |
| S8 | **Distance-segmented delivery** — trusted-partner collection or secure courier with biometric pickup for the remote long tail; real-time dispatch tracking for users | ST | C |
| S9 | **24/7 multilingual front door** `[+]` — staff-light, evidence-driven coverage outside UK office hours (chatbot, callback queue, partner consular network) | FS | new |
| S10 | **Family / group case mode** `[+]` — single account, parallel child applications, single collection appointment | FS | new (from Hassan persona) |

## 6. Hypotheses
*All in the form: If we do X for segment Y, we expect outcome Z by date D, measured by signal S.* `[C discipline]`

- **H1 — Instant reassurance.** If we give users an instant "you're in the system" acknowledgement at first contact (web + SMS), then **phone-call volume per case will fall ≥20%** and **self-reported "I feel reassured" will exceed 70%** — for users in the first 60 minutes after loss. [→ S1] `[C]`
- **H2 — Photo first-time.** If we add on-device photo guidance, **first-attempt acceptance will exceed 85%** (from ~70%) — for all applicants, with larger gains in low-light / older-device segments. [→ S2] `[C]`
- **H3 — Shorter form.** If we cut the form to <8 adaptive pages, **completion time will fall to ≤25 min (EN) / ≤40 min (other)** — narrowing the equity gap. [→ S3] `[C]`
- **H4 — Warmer comms.** If we rewrite the top-5 emails with content design + legal in the room, **inbound contact per case drops ≥15%** with **zero rise in formal complaints**. [→ S4] `[C]`
- **H5 — Better feedback channel.** If we ask at the embassy desk and on the user's phone at collection, **post-service response rises to ≥40%** with usable qualitative signal. [→ S5] `[C]`
- **H6 — Trusted identity handover.** If we introduce a cryptographic + biometric handover, **embassy collection time drops from 15+ to <5 minutes for ≥60% of cases**. [→ S6] `[C]`
- **H7 — Decision support for flagged cases.** If caseworkers use a structured checklist with explainable risk features, **median time per flagged case falls ≥25%** and **inter-rater agreement improves**, without harming detection rates. [→ S7] `[O+C]`
- **H8 — Out-of-hours coverage** `[+]` **.** If we provide a 24/7 multilingual front door (chatbot triage + callback), **median time-to-first-useful-response outside UK office hours falls from hours to <10 min** for users in non-UK time zones, with no rise in misinformation incidents.

## 7. What's the most important thing we need to learn first?
*Held as a **portfolio of three** rather than a single bet — because the four source canvases each surfaced a genuinely different risk and ignoring any of them would be a mistake.* `[C + O + G blended]`

### RA-A — Meta / methodological (Copilot's bet)
> **Will users tell us what happened, if we ask at the right moment in the right channel?**

If not, we can't verify H1–H8 in production. **Fixing the feedback loop is a precondition** for trusting every other change. → tested by Experiment A.

### RA-B — Structural / systemic (OpenClaw's bet)
> **Can TDS safely simplify the application without creating fraud / identity risk?**
> **Will caseworkers and security stakeholders accept structured decision support in sensitive cases?**

These two assumptions decide whether the whole simplification strategy (S3, S7) is even available. → tested by Experiments E and G.

### RA-C — Out-of-hours (no canvas surfaced this — newly named) `[+]`
> **Can we provide a useful first response to users in non-UK time zones at staff-light cost?**

This is the most structural pain in the source PDF (165-min waits, "limited authority" out-of-hours centre) and the gap none of the four canvases tested. → tested by Experiment I.

A **second tier** of risks (in approximate priority): photo client-side detection feasibility (RA-2 / H2); user trust in digital triage during crisis `[J]`; integration legality of biometric handover with diplomatic post `[G]`; airline/border influence on enhanced-check rates `[O]`.

## 8. What's the least amount of work we need to do to learn?
*Cheapest viable experiments. Designed to run in parallel under 4 weeks, with explicit pass/fail thresholds.* `[C format + G coverage + new]`

| ID | Name | Tests | Method | Duration | Pass / Fail |
|---|---|---|---|---|---|
| **EXP-A** | **"Ask at the desk"** | RA-A, H5 | 2 weeks at one high-volume embassy; 1-question (1–5 + 1 sentence) capture on a tablet at collection | 2 wk | ≥40% response → roll out. 20–40% → iterate channel. <20% → kill / rethink. |
| **EXP-B** | **"Photo in the wild"** | H2 | 30-user lab test, mixed devices + lighting | 1 wk | ≥85% first-attempt acceptance → build. 75–85% → iterate. <75% → kill. |
| **EXP-C** | **"Panic page" smoke test** | H1 | A/B on GOV.UK guidance landing with "Get instant help" CTA → stub triage form | 3 wk | CTR ≥15% AND stub completion ≥30% → invest in real flow. |
| **EXP-D** | **Embassy desk time-and-motion** | H6 setup | Observation + interviews at one embassy; classify the 15 min as policy / habit / system limitation | 2 days | Map produced → green-lights handover design spike. |
| **EXP-E** | **Form field audit** | RA-B, H3 | Cross-disciplinary workshop classifying every field of the 14-page form as decision-critical / deferrable / removable | 1 day | ≥30% fields removable or deferrable → green-light form rebuild. |
| **EXP-F** | **Top-5 emails A/B** | H4 | Content + legal jam, then live A/B on new cases | 4 wk | ≥15% drop in inbound contact, 0 rise in complaints → ship to 100%. |
| **EXP-G** | **Fraud caseworker shadow** | RA-B, H7 | 2 caseworkers, 50 historic cases, document the features they actually weigh `[G + O]` | 3 days | Produce v1 explainability template + usable inter-rater agreement → green-light S7 design. |
| **EXP-H** | **Distance long-tail sizing** | strategic | 12-month case data: distance-to-collection histogram | 2 days | Quantify the prize → gate trusted-partner pilot. |
| **EXP-I** | **Out-of-hours wizard-of-oz** `[+]` | RA-C, H8 | 2-week pilot: human-operated chat + callback queue running outside UK office hours from a single landing variant | 2 wk | Median time-to-first-useful-response <10 min AND containment ≥50% → invest in productised version. |

**Running order**
- **Sprint 1 (week 1–2):** EXP-A, EXP-B, EXP-C, EXP-D, EXP-E run in parallel.
- **Sprint 2 (week 3–4):** EXP-F starts. EXP-G, EXP-H, EXP-I run. Sprint 1 decisions logged as ADRs.
- **Sprint 3+:** Scale what passed; kill what didn't; refresh this canvas to v2.

→ Full experiment notes belong in `05-experiments/` using [[_templates/experiment]] (when present).
→ Decisions get logged as ADRs in `07_Decisions/`.

---

## What changed vs each source canvas (audit trail)

- **vs Gemini `[G]`** — kept numeric targets and the caseworker-trust shadow experiment (EXP-G). Added the missing learning-loop, equity, out-of-hours and distance dimensions Gemini didn't address.
- **vs Junie `[J]`** — kept the "user trust in digital triage during crisis" risk as a second-tier risk under RA-C. Replaced the single chatbot bet with a portfolio (S1 + S9) and gave the hypotheses real numbers.
- **vs Copilot `[C]`** — kept the structure, hypothesis discipline, personas, and experiment framing. Tempered the "fix the feedback loop first" framing into a portfolio of 3 riskiest assumptions, not a single bet.
- **vs OpenClaw `[O]`** — adopted the segments lens, journey-stage outcomes, and the structured-decision-support hypothesis (H7). Added the numbers and explicit experiments OpenClaw deferred.
- **New `[+]`** — out-of-hours hypothesis + experiment (H8 / EXP-I); equity gap as a numeric outcome target; user wait-cost as a business outcome; embassy staff as users with their own outcome; family / group case mode (S10); multi-applicant segment.

