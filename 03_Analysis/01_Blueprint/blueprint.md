---
type: blueprint
status: draft
source: "[[02_Extracted/raw_text]]"
tags: [blueprint, MOC]
---

# Service Blueprint — Apply for a Replacement Travel Document

> Reconstructed from the source PDF (pages 5–6). This is the canonical structured view of the service. All downstream analysis links back here.

**Service owner (fictional):** Travel Documents Service (TDS), UK government agency
**Volume:** ~80,000 applications / year
**User context:** UK citizens abroad who have lost a passport; often stressed, sometimes traumatised, frequently far from home, unfamiliar time zones, limited internet access.

---

## Stages

| # | Stage | One-liner |
|---|---|---|
| 1 | Realise & panic | Discovers passport is lost/stolen, often after distressing event. |
| 2 | Apply | Starts online application — personal details, evidence, photo. |
| 3 | Wait | Anxious wait while TDS verifies identity & decides. |
| 4 | Produce & dispatch | Document printed centrally, couriered to embassy. |
| 5 | Collect & travel home | Attends embassy, collects, flies home. |

---

## Stage 1 — Realise and panic

**Narrative:** Someone discovers their passport is lost or stolen. They are abroad, often in a state of panic, sometimes after a theft or other distressing event.

**User actions**
- Searches "lost passport abroad" on their phone
- Visits TDS guidance on GOV.UK
- Seeks help from the local police, the hotel

**Touchpoints**
- TDS guidance page
- Phone line (24/7, but average wait is 18 minutes)
- Embassy social media accounts (rarely monitored)
- Local police station or hotel

**Backstage actions**
- Phone agents work from a 200-page knowledge base
- Out-of-hours calls are routed to a third-party contact centre with limited authority

**Pain points (verbatim from source)**
- Wait times on the phone line reach 165 minutes during the summer.
- Embassy, police and hotel staff have limited or no information, depending on the country.
- Guidance is poorly organised.

→ Linked: [[03_Analysis/04_PainPoints/PP-01-phone-wait-times]], [[03_Analysis/04_PainPoints/PP-02-frontline-staff-info-gap]], [[03_Analysis/04_PainPoints/PP-03-guidance-poorly-organised]]

---

## Stage 2 — Apply

**Narrative:** The citizen starts an online application. They need to provide personal details, travel documents, evidence of identity, and a recent photograph.

**User actions**
- Creates an account
- Fills in a 14-page form
- Uploads a photograph taken on their phone
- Submits and receives a reference number

**Touchpoints**
- Online application form
- Photo upload tool (rejects ~30% of first attempts)
- Confirmation email

**Backstage actions**
- Form data flows into a case management system
- Identity data is auto-checked against government records; "fast-tracked" if identified, or flagged if not (~30%)

**Pain points**
- Average application takes 38 minutes (English first language) / 71 minutes (otherwise).
- No quick resolution if outside office hours (UK timezone).

→ Linked: [[03_Analysis/04_PainPoints/PP-04-application-length]], [[03_Analysis/04_PainPoints/PP-05-photo-rejection-rate]], [[03_Analysis/04_PainPoints/PP-06-out-of-hours-gap]]

---

## Stage 3 — Wait

**Narrative:** The citizen waits, often anxiously, while TDS verifies their identity and decides whether to issue a replacement. Some are asked for more information; some are rejected, but most are approved.

**User actions**
- Waits (average 3.5 working days, longer in busy periods)
- May receive a request for additional information
- May be asked to attend an in-person interview at an embassy

**Touchpoints**
- Status emails (often unclear, sometimes contradictory)
- Embassy interview (for ~8% of cases)
- Rejection letters (legally precise, emotionally cold)

**Backstage actions**
- Photo manually reviewed by a caseworker against ICAO standards (6 minutes per photo)
- Manual cross-checks against fraud databases, police records, immigration history for flagged cases
- Decision: approve, request more info, escalate, or reject

**Pain points**
- 6 minutes per photo review.
- Fraud detection described internally as *"experienced gut feeling supported by spreadsheets."*
- People have to pay extra for extending their stay.

→ Linked: [[03_Analysis/04_PainPoints/PP-07-photo-review-bottleneck]], [[03_Analysis/04_PainPoints/PP-08-fraud-detection-opaque]], [[03_Analysis/04_PainPoints/PP-09-extension-costs]], [[03_Analysis/04_PainPoints/PP-10-status-comms-unclear]]

---

## Stage 4 — Produce and dispatch

**Narrative:** Once approved, the replacement document is produced and dispatched to the nearest embassy or consulate for collection.

**User actions**
- Receives notification of approval
- Receives notification of where and when to collect
- Travels to embassy (sometimes hundreds of miles)

**Touchpoints**
- Approval email
- Collection details email
- Embassy reception

**Backstage actions**
- Passport printed at a central secure facility
- Couriered to the relevant embassy via secure diplomatic post
- Embassy staff log receipt and prepare for collection

**Pain points**
- Diplomatic post is occasionally delayed, with no real-time tracking.

→ Linked: [[03_Analysis/04_PainPoints/PP-11-dispatch-no-tracking]], [[03_Analysis/04_PainPoints/PP-12-embassy-distance]]

---

## Stage 5 — Collect and travel home

**Narrative:** The citizen attends the embassy, collects their passport, and travels home. For some, this is the end of an awful experience. For others, complications continue.

**User actions**
- Attends embassy with proof of ID
- Collects document
- Travels to the airport, attempts to fly
- Sometimes faces additional checks at the border

**Touchpoints**
- Embassy collection desk
- Airline check-in
- Border control (UK and overseas)

**Backstage actions**
- Case is closed
- User satisfaction survey sent 7 days later (response rate: 4%)

**Pain points**
- Embassy staff spend 15+ minutes per collection on identity re-verification.
- The user satisfaction survey is widely ignored — service has very little signal on long-term outcomes.
- Passports produced this way sometimes trigger "enhanced checks" by border control agencies.

→ Linked: [[03_Analysis/04_PainPoints/PP-13-collection-reverify]], [[03_Analysis/04_PainPoints/PP-14-feedback-loop-broken]], [[03_Analysis/04_PainPoints/PP-15-border-enhanced-checks]]

---

## Key numbers at a glance

| Metric | Value |
|---|---|
| Annual volume | 80,000 |
| Phone wait (average / summer peak) | 18 min / 165 min |
| Application length | 14 pages |
| Application time (EN first lang / other) | 38 min / 71 min |
| Photo first-attempt rejection | ~30% |
| Identity auto-check flagged rate | ~30% |
| Average wait for decision | 3.5 working days |
| Embassy interview rate | ~8% |
| Photo manual review time | 6 min |
| Embassy collection re-verify time | 15+ min |
| Satisfaction survey response rate | 4% |

