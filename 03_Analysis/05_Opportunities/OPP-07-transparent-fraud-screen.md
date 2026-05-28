---
type: opportunity
hmw: "How might we make fraud screening defensible, learnable, and faster — without losing the human judgement that catches the weird cases?"
linked_pain_points: ["[[PP-08-fraud-detection-opaque]]"]
riskiest_assumption: "That tacit fraud-detection knowledge can be made explicit enough to support, not replace, expert judgment — without harming detection rates."
tags: [opportunity]
---

# OPP-07 — Transparent Fraud Screen

## How might we…
**How might we make fraud screening defensible, learnable, and faster — without losing the human judgement that catches the weird cases?**

## Why it matters
Addresses: [[PP-08-fraud-detection-opaque]].

## Idea seeds
- Co-design with the existing caseworkers — they hold the model in their heads.
- Decision-record template: every flag captures features used + outcome → corpus for review.
- Explainable risk score as *input* to the caseworker, not a verdict.

## Riskiest assumption
That tacit fraud-detection knowledge can be made explicit enough to support, not replace, expert judgment — without harming detection rates.

## Cheapest viable experiment
Shadow exercise: 50 historic cases, two caseworkers independently. Document the features they actually weighed. That is the first version of the model.

→ see also [[06_Plan/experiment-backlog]]
