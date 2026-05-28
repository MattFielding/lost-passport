---
type: plan
status: draft
tags: [plan, roadmap]
---

# Forward plan — next 2 weeks → next 90 days

Built directly from the Lean UX Canvas: [[05_LeanUXCanvas/lean-ux-canvas]].

## Guiding principles

1. **Learn before building.** Every committed build follows a passed experiment.
2. **Fix the loop first.** [[OPP-05-fix-the-feedback-loop]] is the precondition for trusting any other change.
3. **Parallelise cheap tests.** The three "first" experiments below cost almost nothing and inform almost everything.
4. **Be honest about what's policy vs habit vs system.** Especially for [[OPP-06-trusted-identity-handoff]] and [[OPP-07-transparent-fraud-screen]].

## Next 2 weeks (run these now)

| Sprint | What | Owner placeholder | Output |
|---|---|---|---|
| 1 | Recruit one embassy + run Experiment A (desk feedback). | Service designer | Response-rate %, 1st batch of qualitative quotes |
| 1 | Build photo-guidance prototype + run Experiment B (lab). | Interaction designer + dev | First-attempt acceptance % |
| 1 | Ship "panic page" variant + run Experiment C (smoke test). | Content + analyst | CTR + stub-completion delta |
| 1 | Time-and-motion study at one embassy collection desk. | Service designer | Where the 15+ min actually goes |
| 1 | Form audit: classify every field in the 14-page form as `decision-critical / deferrable / removable`. | Policy + content + dev | Audit doc → input to [[OPP-03-shrink-the-form]] |

Definition of done for the sprint: each experiment has a written *decision* (persevere / pivot / kill) logged in [[07_Decisions]].

## Next 30 days

- Rewrite of the top-5 emails ([[OPP-04-warm-honest-comms]]) — content design + legal in the room together. Soft-launch A/B.
- Design spike on the trusted-identity handover ([[OPP-06-trusted-identity-handoff]]), informed by the time-and-motion data.
- Data exercise sizing the long tail of cases >200 km from collection point ([[OPP-08-honest-distance-segmenting]]).
- Shadow exercise with two fraud caseworkers on 50 historic cases ([[OPP-07-transparent-fraud-screen]]).

## Next 90 days

- If H2 (photo) passes: integrate on-device guidance into production application; phase out manual review for the auto-accepted segment.
- If H3 (shrink form) is supported: launch reduced form to a % of users with a control.
- Roll out moment-of-collection feedback to all embassies that passed Experiment A's bar.
- Decide on the trusted-identity handover scope (which embassies, which cases).

## Success metrics (review monthly)

- Inbound calls per case (↓)
- Median app completion time, EN vs non-EN (↓ gap)
- Photo first-attempt acceptance (↑)
- Embassy desk-time per collection (↓)
- Post-service feedback response rate (↑)
- Caseworker time per case (↓)

→ Individual experiments live in [[06_Plan/experiment-backlog]].
→ Decisions get logged as ADRs in [[07_Decisions]] using [[_templates/adr]].

