# Lean UX Canvas: Travel Documents Service (TDS)

## 1. Business Problem
The Travel Documents Service (TDS) handles 80,000 emergency passport applications annually. The current process is highly manual, error-prone, and slow, leading to excessive operational costs (165-minute call wait times, manual photo reviews, spreadsheet-based fraud checks). The service fails to provide timely, reassuring support to citizens in distress, leading to prolonged stays abroad and poor public perception.

## 2. Business Outcomes
*   **Reduce operational load:** Decrease average call center wait times from 165 minutes to under 15 minutes.
*   **Increase automation:** Reduce manual photo review time (currently 6 mins/photo) and decrease the 30% first-attempt photo rejection rate.
*   **Accelerate processing:** Decrease the average end-to-end processing time, specifically targeting the 71-minute application time for non-native English speakers.
*   **Improve data gathering:** Increase user satisfaction survey response rate from 4%.

## 3. Users
*   **Distressed UK Citizens Abroad:** Often panicked, operating from mobile devices in unfamiliar environments, dealing with potential trauma (theft), and possessing limited local knowledge or internet connectivity.
*   **TDS Caseworkers:** Burdened by manual checks (photos, fraud) and siloed data.
*   **Embassy Staff:** Spending unnecessary time (15+ mins) re-verifying identities at the collection desk.

## 4. User Outcomes & Benefits
*   **Reassurance & Clarity:** Users know exactly what to do, where their application is, and when they can go home.
*   **Ease of Use:** A frictionless, mobile-first application process that doesn't require a 14-page form or complex translation.
*   **Financial/Emotional Relief:** Faster processing means less money spent on emergency accommodation and reduced stress.

## 5. Solutions (Ideas)
*   **Smart Photo Upload:** An on-device tool that guides users to take ICAO-compliant photos, rejecting bad ones instantly *before* submission.
*   **Status Tracker:** A simple, real-time "pizza tracker" for the application and diplomatic pouch, accessible via SMS/WhatsApp or a lightweight web link.
*   **Simplified, Multilingual Form:** A progressive web app (PWA) form that uses clear language, translates easily, and saves state locally in case of internet drops.
*   **QR Code Collection:** A digital pass sent to the user upon approval, allowing embassy staff to scan and instantly verify identity, bypassing the 15-minute manual check.

## 6. Hypotheses
*   **Hypothesis 1:** *If we* implement a real-time status tracker, *then* distressed users will feel more in control, *which will result in* a 40% reduction in status-check phone calls to the contact center.
*   **Hypothesis 2:** *If we* add real-time AI guidance to the photo upload tool, *then* users will submit better photos, *which will result in* reducing the 30% rejection rate and eliminating the 6-minute manual review per photo.
*   **Hypothesis 3:** *If we* provide a multi-language, mobile-optimized form, *then* non-native speakers can complete it faster, *which will result in* their completion time dropping from 71 minutes to closer to the 38-minute average.

## 7. What's the most important thing we need to learn first? (Riskiest Assumptions)
*   **Assumption 1:** Users have enough internet connectivity on their phones to use a new smart upload tool or status tracker.
*   **Assumption 2:** Caseworkers will trust an automated system over their "experienced gut feeling" for fraud checks and photo compliance.
*   **Assumption 3:** We can legally and securely integrate real-time tracking with secure diplomatic post.

## 8. What's the least amount of work we need to do to learn the next most important thing? (Experiments)
*   **Experiment for H1 (Tracker):** Send a daily SMS update to a small cohort of applicants with manual status updates. Measure if this cohort calls the contact center less frequently than the control group.
*   **Experiment for H2 (Photos):** Create a standalone web prototype of the smart photo uploader. Test it with users in a usability lab to see if it actually results in ICAO-compliant photos without human intervention.
*   **Experiment for Caseworker Trust:** Run the automated fraud scoring algorithm quietly in the background alongside the manual spreadsheet process for two weeks. Compare the results and present them to caseworkers to build trust in the automated system.
