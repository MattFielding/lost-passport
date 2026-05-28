"""Seed 8 opportunity note stubs with HMW, linked pains, and riskiest assumption."""
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "03_Analysis" / "05_Opportunities"
base.mkdir(parents=True, exist_ok=True)

OPP = [
 ("OPP-01-instant-reassurance",
  "give a panicked user a sense of 'you're now in the system' within 60 seconds, 24/7",
  ["PP-01-phone-wait-times","PP-06-out-of-hours-gap","PP-02-frontline-staff-info-gap"],
  "That a non-binding 'we've got you' acknowledgement materially reduces anxiety AND inbound call volume.",
  ["Anonymous 'I have lost my passport' panic button on GOV.UK that issues a reference + checklist instantly.",
   "Pre-recorded multilingual voice message at the front of the phone queue with the 5 most useful things to do *now*.",
   "QR poster pack for hotels/hostels/embassies/airports linking to the panic flow.",
   "WhatsApp / SMS fallback so it works on a dying phone with no data."],
  "Smoke test: a single GOV.UK landing page + a fake-door 'Get instant help' button. Measure click-through and completion of a stub triage form vs the current page over 2 weeks."),

 ("OPP-02-photo-first-time",
  "make the photo work first time, on any phone, in bad lighting",
  ["PP-05-photo-rejection-rate","PP-07-photo-review-bottleneck"],
  "That on-device guidance can hit ICAO acceptance reliably enough to safely remove manual review for ~70% of cases.",
  ["Live on-device framing/lighting guidance (think Apple Wallet ID photo).",
   "Auto-crop + auto-flag instead of binary reject — let the user see *why*.",
   "Caseworker-assist mode where the easy 70% are auto-approved and humans handle the tricky 30%."],
  "Lab test: 30 users, varied devices/lighting, target 'first-attempt acceptance >=80%' on a prototype vs current ~70%."),

 ("OPP-03-shrink-the-form",
  "turn 14 pages into the smallest possible adaptive flow, especially for non-English speakers",
  ["PP-04-application-length"],
  "That most of the 14 pages can be auto-filled, deferred, or removed entirely without losing what TDS actually needs to decide.",
  ["Page-by-page audit: for each field, ask 'what decision does this enable, and when?'",
   "Defer non-decision-critical info to after approval.",
   "Auto-fill from prior passport records where consent given.",
   "Plain-language rewrite with translation parity — measure time-to-complete for non-EN speakers as the primary KPI."],
  "Concierge test: a researcher walks 5 non-EN-first-language users through a stripped-down paper form, times completion, captures where they stumble."),

 ("OPP-04-warm-honest-comms",
  "make every status message clear, warm, and useful — even the rejections",
  ["PP-10-status-comms-unclear"],
  "That clearer, warmer comms reduces inbound contact AND does not raise legal/expectation risk.",
  ["Rewrite the 5 most-sent emails (submission, more-info, approval, rejection, collection) with content design + legal in the room together.",
   "Per-email signal: 'was this helpful?' 1-click so we *learn* what's working.",
   "Status page (case-specific) instead of relying on emails alone."],
  "A/B: half of new cases get the rewritten emails for 4 weeks. Measure inbound contact per case + a 1-question email NPS."),

 ("OPP-05-fix-the-feedback-loop",
  "learn what actually happened to users so we can improve at all",
  ["PP-14-feedback-loop-broken"],
  "That users will share outcomes if asked at the right moment, in the right channel, with the right framing.",
  ["Ask at the embassy collection desk in person — staff capture a 1-5 + one sentence.",
   "Replace the 7-day-later survey with a 5-minute-after-collection prompt on the user's phone.",
   "Sample-based qualitative follow-up calls 2 weeks post-return for a stratified slice."],
  "Run the in-person ask at one embassy for 2 weeks. Target: >40% response rate. Compare to current 4%."),

 ("OPP-06-trusted-identity-handoff",
  "make the identity work done online trustworthy enough that embassy collection is a 60-second handover",
  ["PP-13-collection-reverify"],
  "That a cryptographic / biometric handover from the online application to the embassy desk satisfies the assurance requirements that drive the current 15+ min re-verification.",
  ["QR + on-phone biometric match issued at approval time, scanned at desk.",
   "Map which of the 15 minutes is policy, which is habit, which is system limitation.",
   "Pilot at high-volume embassies first (Madrid, Bangkok, Dubai)."],
  "Time-and-motion study at one embassy: where does the 15 minutes actually go? Then prototype a handover that removes the avoidable parts."),

 ("OPP-07-transparent-fraud-screen",
  "make fraud screening defensible, learnable, and faster — without losing the human judgement that catches the weird cases",
  ["PP-08-fraud-detection-opaque"],
  "That tacit fraud-detection knowledge can be made explicit enough to support, not replace, expert judgment — without harming detection rates.",
  ["Co-design with the existing caseworkers — they hold the model in their heads.",
   "Decision-record template: every flag captures features used + outcome → corpus for review.",
   "Explainable risk score as *input* to the caseworker, not a verdict."],
  "Shadow exercise: 50 historic cases, two caseworkers independently. Document the features they actually weighed. That is the first version of the model."),

 ("OPP-08-honest-distance-segmenting",
  "design differently for the users who are far from any embassy",
  ["PP-12-embassy-distance","PP-11-dispatch-no-tracking"],
  "That a small subset of cases (low-risk, well-identified, remote location) could be safely served by trusted-partner collection, courier, or remote issue — without unacceptable security trade-offs.",
  ["Map case data against distance-to-nearest-embassy — quantify the long tail.",
   "Trusted-partner pilot: e.g. UK-aligned consular partner, secure courier with biometric pickup.",
   "Real-time dispatch tracking (even just for the user, not the document) — reduce information void."],
  "Data exercise first (no live users): how many of last year's 80k cases were >200 km from collection point? That sizes the prize."),
]

for slug, hmw, pains, risk, ideas, exp in OPP:
    pid = "-".join(slug.split("-")[:2])
    title = " ".join(w.capitalize() for w in slug.split("-")[2:])
    pain_links = ", ".join(f"[[{p}]]" for p in pains)
    ideas_md = "\n".join(f"- {i}" for i in ideas)
    body = f"""---
type: opportunity
hmw: "How might we {hmw}?"
linked_pain_points: [{", ".join(f'"[[{p}]]"' for p in pains)}]
riskiest_assumption: "{risk}"
tags: [opportunity]
---

# {pid} — {title}

## How might we…
**How might we {hmw}?**

## Why it matters
Addresses: {pain_links}.

## Idea seeds
{ideas_md}

## Riskiest assumption
{risk}

## Cheapest viable experiment
{exp}

→ see also [[06_Plan/experiment-backlog]]
"""
    (base / f"{slug}.md").write_text(body, encoding="utf-8")

print(f"Wrote {len(OPP)} opportunity notes to {base}")

