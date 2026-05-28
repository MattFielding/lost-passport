"""One-shot seeder: writes the 15 pain-point notes derived from the source PDF."""
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "03_Analysis" / "04_PainPoints"
base.mkdir(parents=True, exist_ok=True)

PP = [
 ("PP-01-phone-wait-times","1-Realise",5,4,5,
  "Wait times on the phone line reach 165 minutes during the summer.",
  "Distressed citizens trying to get human help",
  "Stage 1 — immediately after realising the loss",
  "When users are most panicked and need reassurance, the channel they instinctively reach for is essentially closed."),
 ("PP-02-frontline-staff-info-gap","1-Realise",4,4,4,
  "Embassy, police and hotel staff have limited or no information, depending on the country.",
  "Anyone seeking help in person locally",
  "Stage 1",
  "The natural local helpers don't know what to say, sending users in circles."),
 ("PP-03-guidance-poorly-organised","1-Realise",3,5,4,
  "Guidance is poorly organised.",
  "Anyone searching/finding the TDS guidance page",
  "Stage 1 -> 2 transition",
  "Slows the user from realisation to action; increases anxiety; drives calls into the phone queue."),
 ("PP-04-application-length","2-Apply",4,5,5,
  "Average application takes 38 minutes (English first language) / 71 minutes (otherwise). The form is 14 pages.",
  "All applicants, disproportionately non-English first language",
  "Stage 2",
  "Equity issue: the service is nearly 2x slower for non-native English speakers — exactly the people likely to be most isolated."),
 ("PP-05-photo-rejection-rate","2-Apply",4,5,5,
  "Photo upload tool rejects ~30% of first attempts.",
  "All applicants uploading a phone photo",
  "Stage 2",
  "Failure happens to nearly a third of users at the most stressful step, with limited connectivity. Likely abandonments."),
 ("PP-06-out-of-hours-gap","2-Apply",4,4,4,
  "No quick resolution if outside of office hours (UK timezone).",
  "Users in non-UK time zones — i.e. literally everyone using this service",
  "Stages 2 + 3",
  "A UK-timezone-shaped service for a problem that is by definition not in the UK."),
 ("PP-07-photo-review-bottleneck","3-Wait",3,5,5,
  "6 minutes per photo review, done manually by a caseworker against ICAO standards.",
  "All applicants (causes delay); also caseworker workload",
  "Stage 3",
  "80,000 x 6 min ~ 8,000 caseworker hours/year on photo review alone. Prime automation candidate."),
 ("PP-08-fraud-detection-opaque","3-Wait",4,3,5,
  "The fraud detection process is described internally as 'experienced gut feeling supported by spreadsheets'.",
  "Flagged applicants (~30%); also TDS as an organisation",
  "Stage 3",
  "Decisions affecting citizens' ability to return home rest on tacit, unauditable judgment. Risk: bias, inconsistency, no learning loop."),
 ("PP-09-extension-costs","3-Wait",3,4,3,
  "People have to pay extra for extending their stay while they wait.",
  "Applicants whose travel/accommodation runs out during the 3.5+ day wait",
  "Stage 3",
  "Financial harm scales with delay. Strong incentive to reduce wait times AND to acknowledge / signpost the cost."),
 ("PP-10-status-comms-unclear","3-Wait",4,4,4,
  "Status emails are often unclear, sometimes contradictory. Rejection letters are legally precise, emotionally cold.",
  "All waiting applicants; especially the rejected/asked-for-more",
  "Stage 3",
  "Communication is the entire product during the wait stage. Poor comms multiplies anxiety and inbound calls."),
 ("PP-11-dispatch-no-tracking","4-Produce",3,3,4,
  "Diplomatic post is occasionally delayed, with no real-time tracking.",
  "Applicant waiting for collection notification; embassy staff",
  "Stage 4",
  "User cannot plan onward travel; embassy cannot give a confident answer. Information void = more inbound contact."),
 ("PP-12-embassy-distance","4-Produce",4,3,3,
  "Travels to embassy (sometimes hundreds of miles) for collection.",
  "Applicants not near a UK embassy",
  "Stage 4 -> 5",
  "Physical collection is a structural constraint — cost, time, sometimes safety. Are there segments where remote issue is viable?"),
 ("PP-13-collection-reverify","5-Collect",3,5,5,
  "Embassy staff spend 15+ minutes per collection on identity re-verification.",
  "Embassy staff; applicants at the desk",
  "Stage 5",
  "80,000 x 15 min ~ 20,000 embassy-staff hours/year. Suggests the identity work done earlier isn't trusted/reusable at collection."),
 ("PP-14-feedback-loop-broken","5-Collect",4,5,5,
  "User satisfaction survey sent 7 days later has a 4% response rate. Service has very little signal on long-term outcomes.",
  "TDS as a learning organisation; future users",
  "Stage 5 (post-service)",
  "Without outcome signal, every other improvement is flying blind. Fixing the feedback loop is a meta-pain-point."),
 ("PP-15-border-enhanced-checks","5-Collect",3,3,4,
  "Passports produced this way sometimes trigger 'enhanced checks' by some border control agencies.",
  "Travellers using the replacement document",
  "Stage 5 (travel home)",
  "The 'end' of the service isn't actually the end — downstream friction at borders extends the trauma."),
]

for slug, stage, sev, freq, ev, quote, who, when, why in PP:
    score = sev*freq*ev
    parts = slug.split("-")
    pid = parts[0] + "-" + parts[1]
    title = " ".join(w.capitalize() for w in parts[2:])
    body = f"""---
type: pain-point
stage: "{stage}"
severity: {sev}
frequency: {freq}
evidence_strength: {ev}
score: {score}
tags: [pain]
links: ["[[blueprint]]"]
---

# {pid} — {title}

**Quote / data from source:**
> {quote}

**Who feels it:** {who}
**When in the journey:** {when}
**Why it hurts:** {why}

**Score:** severity {sev} x frequency {freq} x evidence {ev} = **{score}**

**Related:** [[blueprint]]
"""
    (base / f"{slug}.md").write_text(body, encoding="utf-8")

print(f"Wrote {len(PP)} pain-point notes to {base}")

