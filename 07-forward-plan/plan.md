# Forward Plan

## Recommendation

Focus the first iteration on reducing crisis confusion and avoidable application failure. These sit early in the journey, affect the largest user group, and should reduce downstream support and casework demand.

## Next 5 Steps

1. Validate the blueprint with stakeholders: TDS operations, casework, phone support, embassy staff, and fraud/security.
2. Gather missing evidence: call reasons, photo rejection reasons, form analytics, abandonment, repeat-contact rates, status-email contact triggers.
3. Prototype the crisis triage flow and photo/status improvements.
4. Run quick user tests with realistic crisis scenarios and mobile constraints.
5. Use test results to choose one thin end-to-end service improvement for build or deeper discovery.

## Key Questions

- What are the top reasons users call before starting or during the application?
- Which photo rejection reasons account for the 30% first-attempt failure rate?
- Which fields or evidence requirements drive the 38/71-minute completion times?
- What proportion of waits are driven by photo review, identity flags, fraud checks, or diplomatic post?
- What downstream issues occur at airline check-in and border control, and how often?

## Suggested Thin Slice

Design and test a mobile-first "I lost my passport abroad" triage and application-start experience:

- Confirms urgency, location, travel date, and immediate safety.
- Gives the user a short checklist of what they need before applying.
- Explains what will happen after submission and realistic timings.
- Routes photo capture through clearer guidance before upload.
- Sets expectation for when to call, when not to call, and what support can actually do.

## Decision Log

- 2026-05-28: Initial repo structure created around extract -> map -> pain points -> opportunities -> experiments -> Lean UX canvas -> forward plan.
