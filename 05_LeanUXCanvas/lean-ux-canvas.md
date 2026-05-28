---
type: lean-ux-canvas
status: draft-v1
canvas: "Jeff Gothelf — Lean UX Canvas (8 boxes)"
tags: [canvas, leanux]
---

# Lean UX Canvas — Apply for a Replacement Travel Document

> Draft v1, built from the source PDF only. Every claim here is testable; the boldest should be tested first. See [[04_Synthesis/synthesis]] for the reasoning trail and [[06_Plan/experiment-backlog]] for how we'll falsify these.

---

## 1. Business problem

The Travel Documents Service (TDS) currently serves ~80,000 UK citizens a year who have lost their passport abroad. Operational costs are inflated by avoidable contact volume (165-minute phone waits in summer suggest a service starved of front-door capacity), manual photo review (~8,000 caseworker hours/year), and embassy collection re-verification (~20,000 staff hours/year). At the same time, the service has effectively no signal on outcomes (4% survey response), so the organisation cannot tell whether changes improve or harm the experience. The reputational risk of poorly-handled cases — distressed citizens, "emotionally cold" rejection letters, border-control complications — is borne by the FCDO.

## 2. Business outcomes
*Signals that tell us the business problem is being solved.*

- ↓ Inbound phone volume per case (proxy for: people feel informed).
- ↓ Average wait time at peak (target: <30 min by next summer).
- ↓ Caseworker time per case (photo review + flagged-case handling).
- ↓ Embassy desk-time per collection.
- ↑ Post-service feedback response rate (target: >30%, from 4%).
- ↑ % of cases resolved without a request-for-more-info round-trip.

## 3. Users & customers
*Who the service is for.*

- **Primary users (citizens):** UK passport holders abroad who have just lost/had stolen a travel document. See [[03_Analysis/02_Personas/_index]]:
  - [[priya-solo-backpacker]] — solo, time-pressured, phone-only.
  - [[hassan-family-traveller]] — multi-applicant, distant from embassy.
  - [[marta-older-traveller]] — second-language English, post-trauma.
- **Secondary users (staff):** TDS caseworkers, phone agents, embassy desk staff, the third-party out-of-hours contact centre.
- **Stakeholders:** FCDO, partner agencies (police, border control), local consular partners.

## 4. User outcomes & benefits
*What users are trying to achieve, and why.*

- "Feel safe, fast." Within minutes of realising the loss, feel that the UK government has them.
- "Get home." A document that works at check-in and at the border.
- "Without losing dignity." Not be asked too much, too coldly, while traumatised.
- "Without paying twice." Avoid extra accommodation, travel and translation costs caused by the service's own delays.

## 5. Solutions
*Things we might build / change. To be ranked by impact × testability.*

| # | Solution | Type |
|---|---|---|
| S1 | "I've lost my passport" instant-acknowledgement flow (web + SMS/WhatsApp fallback), 24/7 multilingual. → [[OPP-01-instant-reassurance]] | Frontstage |
| S2 | On-device photo guidance + auto-accept for the easy majority. → [[OPP-02-photo-first-time]] | Frontstage + backstage |
| S3 | Adaptive, plain-language application — half the length, parity for non-English speakers. → [[OPP-03-shrink-the-form]] | Frontstage |
| S4 | Rewritten status & rejection comms, plus a per-case status page. → [[OPP-04-warm-honest-comms]] | Comms |
| S5 | Replace the 7-day-later survey with a moment-of-collection in-person + on-phone capture. → [[OPP-05-fix-the-feedback-loop]] | Research ops |
| S6 | Trusted-identity handover from online app to embassy desk. → [[OPP-06-trusted-identity-handoff]] | Backstage |
| S7 | Explainable, caseworker-assisted fraud screening. → [[OPP-07-transparent-fraud-screen]] | Backstage |
| S8 | Distance-segmented delivery model (trusted partner / courier for the long tail). → [[OPP-08-honest-distance-segmenting]] | Strategic |

## 6. Hypotheses
*If we do [solution] we expect [outcome] for [user].*

- **H1:** If we give users an instant "you're in the system" acknowledgement at first contact (web/SMS), then phone-call volume per case will fall ≥20% and a self-reported "I feel reassured" rate will exceed 70% — for users in the first 60 minutes after loss. [→ S1]
- **H2:** If we add on-device photo guidance, first-attempt acceptance will exceed 85% (from ~70%) — for all applicants, with a larger improvement for low-light / older-device segments. [→ S2]
- **H3:** If we cut the form to <8 pages with adaptive questions, completion time will fall to ≤25 min EN / ≤40 min other-language — narrowing the equity gap. [→ S3]
- **H4:** If we rewrite the top-5 emails with content design + legal in the room, inbound contact per case drops ≥15% with no rise in formal complaints. [→ S4]
- **H5:** If we ask at the embassy desk, post-service feedback response rises to ≥40% with usable qualitative signal. [→ S5]
- **H6:** If we introduce a trusted-identity handover, embassy collection time drops from 15+ to <5 minutes for ≥60% of cases. [→ S6]

## 7. What's the most important thing we need to learn first?
*The riskiest assumption.*

**RA-4 from [[04_Synthesis/synthesis]]:**
> Users will share outcomes with us if we ask at the right moment in the right channel.

We pick this first because **without a working feedback loop, none of H1–H6 are verifiable in production.** Fixing learning is a precondition for trusting anything else we do.

A close second is **RA-2 (photo acceptance)** because it unlocks the largest single backstage capacity gain (manual review) and is independently testable in a lab in <2 weeks.

## 8. What's the least amount of work we need to do to learn?
*The smallest experiment that resolves #7.*

- **Experiment A — "Ask at the desk":** For 2 weeks at one high-volume embassy, ask every collecting citizen a 1-question (1–5 + one sentence) capture on a tablet. Target ≥40% response.
- **Experiment B — "Photo in the wild":** Lab test of an on-device guidance prototype across 30 users / mixed devices / lighting. Target ≥80% first-attempt acceptance.
- **Experiment C — "Panic page smoke test":** A single GOV.UK landing variant with an "I've lost my passport — get instant help" CTA + stub triage. Measure CTR and stub completion vs current page.

All three are designed to run in parallel, in under 3 weeks, with negligible cost.

→ Full backlog in [[06_Plan/experiment-backlog]].

