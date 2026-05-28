# Action Plan: Moving Forward

Based on the analysis and Lean UX Canvas, here is the immediate action plan for the team to begin validating our riskiest assumptions and iterating on solutions.

## Phase 1: Empathy & Baseline (Week 1)
*   **Action:** Contact the call center and listen to 10 recorded calls from distressed users to understand the immediate emotional state and specific points of confusion.
*   **Action:** Map the current 14-page form. Identify which fields are legally mandatory vs. "nice to have" to begin aggressive pruning.
*   **Action:** Speak to 2-3 embassy staff members to understand exactly what happens during the 15-minute re-verification process at collection.

## Phase 2: Rapid Experimentation (Weeks 2-3)
*   **Experiment 1: The "Wizard of Oz" Status Tracker.**
    *   *What:* For a small subset of new applications, have a team member manually send an SMS or WhatsApp message at each stage change (Received, In Review, Printed, In Transit, Ready for Collection).
    *   *Why:* To validate Hypothesis 1. If we proactively update users, does it reduce anxiety and calls to the 165-minute wait line?
*   **Experiment 2: Photo Pre-flight Check Prototype.**
    *   *What:* Build a simple HTML/JS prototype of a camera tool that uses basic client-side logic (e.g., face detection APIs) to guide framing and lighting.
    *   *Why:* To validate Hypothesis 2. Test this prototype with 5 people to see if they can successfully take an ICAO-compliant photo on the first try.

## Phase 3: Stakeholder Alignment (Week 4)
*   **Action:** Present the findings from the Rapid Experimentation phase to TDS leadership.
*   **Action:** Address the "gut feeling" fraud checks. Propose a data science spike to evaluate how a simple risk matrix might compare against historical spreadsheet data.
*   **Action:** Discuss the feasibility of providing diplomatic pouch tracking data to a user-facing system.

## Long-term Vision to Keep in Mind
*   Moving away from a monolithic 14-page web form to a conversational UI or progressive web app.
*   Shifting from reactive customer service to proactive reassurance.
*   Empowering embassy staff with digital verification tools rather than manual paperwork.
