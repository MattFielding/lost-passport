---
type: synthesis
status: draft
tags: [synthesis]
---

# Synthesis — themes, problem statement, riskiest assumptions

Inputs: [[blueprint]], [[03_Analysis/04_PainPoints/_index]], [[03_Analysis/02_Personas/_index]], [[03_Analysis/03_JourneyMap/journey-map]].

## Four themes across the service

### 1. The service is built for UK office hours; the problem isn't
Out-of-hours gap, phone wait times, "limited authority" of after-hours contact centre. Whatever else changes, the time-zone mismatch is structural. → [[PP-01-phone-wait-times]], [[PP-06-out-of-hours-gap]]

### 2. Effort is loaded onto the user at their worst moment
14 pages, 30% photo rejection, 71 minutes for non-English-first-language users. The application is hardest precisely when users are least capable of completing it. → [[PP-04-application-length]], [[PP-05-photo-rejection-rate]]

### 3. The wait is silent and cold
Status emails unclear, rejections "legally precise, emotionally cold", fraud screening described as "gut feeling and spreadsheets". The user has to invent their own narrative to fill the silence — and it's usually a bad one. → [[PP-10-status-comms-unclear]], [[PP-08-fraud-detection-opaque]]

### 4. The service can't learn
4% survey response means the entire feedback loop is broken. Without outcome data, every other improvement is unverifiable. Improving this is a *precondition* for everything else. → [[PP-14-feedback-loop-broken]]

## Problem statement (working draft)

> **UK citizens who have just lost their passport abroad need to feel safely "in the system" within minutes, complete a humane and proportionate application, and trust that the service will get them home — but today the service runs on UK office hours, asks too much at the worst moment, communicates coldly during a multi-day silence, and learns almost nothing about what actually happened. The result is avoidable trauma for the user and an organisation flying blind.**

## Riskiest assumptions (to test before building anything big)

| # | Assumption | If wrong, then… | Test in |
|---|---|---|---|
| RA-1 | A non-binding "you're in the system" acknowledgement reduces anxiety + call volume. | The reassurance flow doesn't move the needle on either metric. | [[OPP-01-instant-reassurance]] |
| RA-2 | On-device photo guidance can reach acceptance rates that justify removing manual review for the easy majority. | Caseworker review remains a structural bottleneck. | [[OPP-02-photo-first-time]] |
| RA-3 | Most of the 14-page form is either deferrable or removable without losing what TDS actually needs to decide. | Form length is a real constraint, not a habit. | [[OPP-03-shrink-the-form]] |
| RA-4 | Users will tell us what happened if asked at the right moment, in the right channel. | The 4% response rate is a property of users, not of the channel — and we'll have to invest much more to learn. | [[OPP-05-fix-the-feedback-loop]] |
| RA-5 | The identity assurance gap that drives 15+ minutes at the embassy desk can be closed by a trusted handover from the online application. | Embassy re-verification is policy, not friction — and won't move. | [[OPP-06-trusted-identity-handoff]] |

## What this tells us about sequencing

- **Fix the feedback loop first** (RA-4 / [[OPP-05-fix-the-feedback-loop]]) — without it, we can't tell if anything else worked.
- **Then attack Stage 1 and Stage 2** ([[OPP-01-instant-reassurance]], [[OPP-02-photo-first-time]], [[OPP-03-shrink-the-form]]) — biggest user pain, fastest learning.
- **Communications rewrite** ([[OPP-04-warm-honest-comms]]) can run in parallel — low cost, low risk, fast signal.
- **Identity handover** ([[OPP-06-trusted-identity-handoff]]) is bigger and slower; start with the time-and-motion study now so the design phase has the data.
- **Fraud transparency** ([[OPP-07-transparent-fraud-screen]]) and **distance segmenting** ([[OPP-08-honest-distance-segmenting]]) are strategic bets — frame, don't build yet.

