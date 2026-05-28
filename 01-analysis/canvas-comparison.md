---
type: analysis
status: draft
tags: [comparison, leanux, meta]
inputs:
  - "[[00-source/01_Lean_UX_Canvas-gemini]]"
  - "[[00-source/canvas-junie]]"
  - "[[00-source/lean-ux-canvas-copilot]]"
  - "[[00-source/lean-ux-canvas-openclaw]]"
---

# Lean UX Canvas — Cross-canvas comparison (Gemini · Junie · Copilot · OpenClaw)

> Four AI-generated Lean UX Canvases for the **Apply for a Replacement Travel Document** brief. This note compares them box-by-box, highlights agreement, divergence, blind spots, and recommends a synthesised "best of" canvas.

---

## TL;DR

| Dimension | Verdict |
|---|---|
| Strong consensus on the **problem space** | All 4 name the same pain points (phone waits, photo rejection, manual review, opaque waiting, low feedback). |
| Strong consensus on the **solution shortlist** | All 4 propose: photo guidance, status tracker, simpler form, better triage. |
| Real divergence on **what to learn first** | This is where the four canvases differ most — and the divergence is the most interesting signal in this set. |
| Quality ranking (judged against Gothelf's 8 boxes) | **Copilot > Gemini > OpenClaw > Junie**. See [Quality ranking](#quality-ranking). |
| Biggest collective blind spot | None of the four seriously address **out-of-hours / time-zone mismatch** as a riskiest assumption, even though all four notice it as a pain. |

---

## At-a-glance matrix

| Box | Gemini | Junie | Copilot | OpenClaw |
|---|---|---|---|---|
| 1. Business problem | Ops cost + reputation, very metric-heavy | Short, generic | Cost-quantified (8k + 20k hours/year) + reputational risk to FCDO | Demand-led framing ("avoidable demand") |
| 2. Business outcomes | 4 specific numeric targets | 4 numeric targets | 6 directional + 2 numeric targets | 5 directional, no numbers |
| 3. Users | 3 groups, terse | 3 groups, terse | 3 named proto-personas + staff + stakeholders | 2 user tiers, names *segments* (limited internet, limited English, trauma, remote) |
| 4. User outcomes | 3 outcome themes | 4 benefit bullets | 4 first-person outcome statements | 5 verb-led outcomes mapped to journey stages |
| 5. Solutions | 4 concrete features | 4 concrete features | 8 solutions tagged frontstage / backstage / strategic | 7 solutions, journey-stage organised |
| 6. Hypotheses | 3, full "If/Then/Result" form, numeric | 2, partial form | 6, full form with numeric targets and segment | 4, qualitative directional |
| 7. Riskiest to learn | 3 assumptions (connectivity, caseworker trust, legal/diplo) | 1 (chatbot in panic) | 1 named + reasoning ("fix feedback loop first") | 5 assumptions listed |
| 8. Smallest experiment | 3 experiments, one per assumption | 1 prototype test | 3 parallel cheap experiments with success criteria | Pointer to external backlog file |

---

## Where the canvases agree

The four authors converge on a remarkably similar picture of the service. This is itself useful: it means the source PDF was unambiguous about the problem space.

**Universally identified pain points:**
- 165-minute phone waits (or "long phone waits").
- 30% photo rejection / 6-minute manual photo review.
- 14-page form, especially for non-English speakers.
- Opaque / cold status communications during the wait.
- 4% satisfaction-survey response → no outcome signal.

**Universally proposed solutions (in some form):**
- Photo validation on-device / in-browser → all 4
- Real-time status tracking ("pizza tracker") → 3 of 4 (Gemini, Junie, OpenClaw; Copilot says "per-case status page" + comms rewrite)
- Simpler / adaptive / multilingual form → all 4
- Crisis triage / instant reassurance flow → 3 of 4 (Junie, Copilot, OpenClaw)

**Convergent hypothesis:** *Real-time / clearer status → fewer phone calls.* All four canvases state a version of this.

→ **Implication:** the problem space is well understood. The interesting work is now about **what to learn first**, in what order, and with what evidence — i.e. boxes 7 and 8.

---

## Where the canvases diverge

### Divergence 1 — Framing of the business problem

| Canvas | Framing |
|---|---|
| Gemini | **Operational efficiency**: cost, manual labour, errors. |
| Junie | **Stress + overhead**: one-line problem; thin. |
| Copilot | **Two-sided**: ops cost (quantified hours/year) **plus** organisational learning failure **plus** reputational risk. |
| OpenClaw | **Demand management**: the service *generates* its own avoidable demand. |

These four framings will lead to different roadmaps. Gemini's optimises for throughput; OpenClaw's optimises for upstream prevention; Copilot's foregrounds a *learning deficit* (which is unique and important); Junie's is too thin to discriminate.

### Divergence 2 — Users vs segments vs personas

- **Gemini, Junie:** treat users as a single homogeneous group (with staff as a sub-group).
- **OpenClaw:** named **high-need segments** — limited internet, limited English, trauma, urgent travel, remote embassy access. This is closer to service-design thinking.
- **Copilot:** named **proto-personas** (Priya, Hassan, Marta), each tied to a dominant stressor. This is closer to product / UX thinking.

Neither personas nor segments is "right" — they are complementary lenses. **The strongest synthesis would use OpenClaw's segments as eligibility cohorts for experiments AND Copilot's personas for design empathy.**

### Divergence 3 — Hypothesis discipline

- **Copilot's 6 hypotheses are the most testable**: each has a *quantified target* AND a *segment*. E.g. "first-attempt acceptance >85% (from ~70%)" — you can pass/fail this.
- **Gemini's 3 hypotheses** are also numeric and full-form, slightly less specific on segment.
- **OpenClaw's 4 hypotheses** are directional ("fewer calls", "lower rejection rate") — they describe a direction but don't define success.
- **Junie's 2 hypotheses** are the weakest: "reduce phone inquiries and increase user trust" — no number, no segment, no falsification rule.

A hypothesis you can't falsify isn't a hypothesis; it's a wish.

### Divergence 4 — What to learn first (the most interesting split)

This is where the four canvases reveal genuinely different theories of the problem.

| Canvas | Riskiest assumption | Implicit theory |
|---|---|---|
| Gemini | *Connectivity, caseworker trust, legal/diplomatic feasibility* | "The risk is in delivery — can we ship the obvious solutions?" |
| Junie | *Will users trust an AI chatbot in panic?* | "The risk is in user adoption of a specific solution." |
| Copilot | *Will users tell us what happened, if we ask at the right moment?* | "The risk is that we can't **learn**. Fix the feedback loop first or nothing else is verifiable." |
| OpenClaw | *5 systemic risks: digital use in crisis; client-side photo detection; simplification vs fraud risk; staff acceptance; external influence on airlines/borders.* | "The risk is structural — multiple co-dependent assumptions need stress-testing." |

**These are four genuinely different bets:**
- Gemini bets that the *what* is settled; the risk is the *how*.
- Junie bets on a single product feature (chatbot) and risks all eggs in that basket.
- Copilot bets that *learning capacity* is the upstream constraint.
- OpenClaw bets that the service is a *system* and won't yield to single-feature changes.

Copilot's framing is the most defensible **methodologically** (you genuinely can't trust H1–H6 without a feedback loop). OpenClaw's framing is the most defensible **strategically** (the risks it names are the ones that will kill the programme, not just an experiment).

### Divergence 5 — Experiment design

- **Copilot:** 3 named experiments, each with cost, duration, and explicit success thresholds ("≥40% response", "≥80% first-attempt acceptance"). Parallelisable in <3 weeks.
- **Gemini:** 3 experiments, one per riskiest assumption — clean 1:1 mapping but no quantitative pass/fail.
- **Junie:** 1 experiment (prototype + user test) — not a real backlog.
- **OpenClaw:** Defers to an external backlog file — useful if the file exists, an empty box if it doesn't.

### Divergence 6 — Voice / writing style

| Canvas | Voice |
|---|---|
| Gemini | Crisp, ops-led, target-driven. Reads like a delivery manager. |
| Junie | Terse, generic, low-detail. Reads like a brainstorm draft. |
| Copilot | Heavy on caveats, links, segmentation, equity framing. Reads like a service designer. |
| OpenClaw | Stage-aware, system-thinking, restrained. Reads like a strategist or principal designer. |

---

## Blind spots — what *none* of the canvases handle well

1. **Time-zone / out-of-hours as a riskiest assumption.** All four notice the UK-office-hours problem; none make it a thing to test. Yet it's a *structural* assumption (we can/can't operate 24/7) that affects every other change.
2. **Embassy distance for the long tail.** Copilot mentions it (S8 / OPP-08); the other three do not name it as a solution or risk.
3. **Cost to the user during the wait.** The "users pay extra to extend their stay" pain is in the source PDF; none of the four canvases reflect it in business outcomes or user benefits.
4. **Border / downstream "enhanced checks".** Only Gemini and Copilot mention this; none treat it as a riskiest assumption even though it's where the service's reputation is actually adjudicated.
5. **Equity framing.** Only Copilot quantifies the EN vs non-EN gap (38 vs 71 min) as an explicit outcome target. The other three notice the language pain but don't commit to closing the gap.
6. **Embassy / consular staff as users.** All four mention them, but none frame outcomes *for* them (e.g. "caseworkers spend more time on hard cases, not photo review"). They are treated as cost centres, not as users.

---

## Quality ranking

Judged against Jeff Gothelf's stated intent for each box (testability, falsifiability, clear linkage from outcomes → solutions → hypotheses → experiments).

### 1st — Copilot
**Strengths:** Quantified hypotheses with segments; explicit reasoning for which assumption to test first; three parallel cheap experiments with pass/fail criteria; named proto-personas; equity framing. **Weaknesses:** Density (some boxes verge on long); leans on wiki-links that won't render outside the vault; overweights "fix the feedback loop" — defensible but debatable.

### 2nd — Gemini
**Strengths:** Sharp numeric targets in outcomes and hypotheses; clean 1:1 mapping of riskiest assumption → experiment; pragmatic delivery voice. **Weaknesses:** Single-lens framing (operational); doesn't address learning loop; users not segmented; misses structural risks like time-zone and equity.

### 3rd — OpenClaw
**Strengths:** Best segments framing; best system-thinking on riskiest assumptions; coherent stage-by-stage structure. **Weaknesses:** No numbers in outcomes or hypotheses → can't tell if any of it succeeded; defers experiments to an external file (compliance gap); hypothesis language is too soft to act on.

### 4th — Junie
**Strengths:** Concise; identifies the right pains; the chatbot question is a real risk worth thinking about. **Weaknesses:** Too thin overall; only 2 hypotheses, neither falsifiable; only 1 experiment; users not segmented; bets the canvas on chatbot adoption without justifying that bet.

---

## Recommended synthesis ("best of" canvas)

If you were to merge the four:

- **Box 1 (Problem):** Copilot's two-sided framing + OpenClaw's "avoidable demand" lens.
- **Box 2 (Business outcomes):** Gemini's specific numbers + Copilot's learning-loop and equity targets.
- **Box 3 (Users):** OpenClaw's segments **as eligibility cohorts** + Copilot's named personas **as design empathy**.
- **Box 4 (User outcomes):** Copilot's first-person statements, mapped to OpenClaw's journey-stage verbs.
- **Box 5 (Solutions):** Copilot's 8-row table (it's a superset of the other three).
- **Box 6 (Hypotheses):** Copilot's H1–H6 (most falsifiable), plus an explicit hypothesis on out-of-hours/time-zone that *none* of the four currently include.
- **Box 7 (Riskiest):** Copilot's "fix the feedback loop first" AND OpenClaw's structural risks (esp. simplification-vs-fraud and staff acceptance) — held as a portfolio, not a single bet.
- **Box 8 (Smallest experiment):** Copilot's 3 parallel experiments + Gemini's caseworker-trust shadow test + one new one on time-zone coverage.

→ When you're ready, I can write this synthesised canvas as `05-canvas/lean-ux-canvas-synthesis.md`.

---

## Methodological note — what this comparison shows about AI-generated canvases

- **Convergence on problem space → the source was strong.** When all four AIs name the same pains, the brief is doing the work.
- **Divergence on *what to learn first* is the real signal.** This is where each model's implicit theory of the problem leaks through, and where a human reviewer adds most value.
- **Hypothesis discipline is a reliable quality signal.** Falsifiable, quantified, segmented hypotheses correlate with stronger canvases overall.
- **None of the four covered everything.** The blind-spot list above is what a human service designer reviewing four AI outputs is uniquely positioned to catch.

