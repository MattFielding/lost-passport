# Blueprint Data

Cleaned from `extracted-text.md`. Wording is lightly normalised for readability; facts and metrics are preserved.

## Context

UK citizens who lose passports abroad need an emergency replacement so they can return home. The fictional Travel Documents Service (TDS) handles online applications, identity verification, document production, and consular collection.

The service handles around 80,000 people a year. Users are often stressed, sometimes traumatised, frequently far from home, in unfamiliar time zones, and may have limited internet access.

## Stages

| Stage | Narrative | User actions | Touchpoints | Backstage actions | Pain points |
| --- | --- | --- | --- | --- | --- |
| 1. Realise and panic | User discovers passport is lost or stolen abroad, often after theft or distressing event. | Searches "lost passport abroad"; visits TDS guidance on GOV.UK; seeks help from local police or hotel. | TDS guidance page; 24/7 phone line with 18-minute average wait; embassy social media accounts rarely monitored; local police station or hotel. | Phone agents use a 200-page knowledge base; out-of-hours calls route to a third-party contact centre with limited authority. | Phone waits reach 165 minutes in summer; embassy, police, and hotel staff have limited or no information depending on country; guidance is poorly organised. |
| 2. Apply | User starts online application and provides personal details, travel documents, identity evidence, and a recent photo. | Creates account; completes 14-page form; uploads phone photo; submits and receives reference number. | Online application form; photo upload tool rejects about 30% of first attempts; confirmation email. | Form data enters case management; identity auto-checks against government records; identified users are fast-tracked; about 30% are flagged. | Average application takes 38 minutes for first-language English users and 71 minutes for others; no quick resolution outside UK office hours. |
| 3. Wait | User waits while TDS verifies identity and decides whether to issue a replacement document. Some users are asked for more information, rejected, or approved. | Waits an average 3.5 working days, longer in busy periods; may receive request for more information; may be asked to attend embassy interview. | Status emails often unclear or contradictory; embassy interview for about 8% of cases; rejection letters are legally precise but emotionally cold. | Photo manually reviewed against ICAO standards; flagged cases get manual fraud, police, and immigration cross-checks; decision is approve, request more information, escalate, or reject. | Photo review takes 6 minutes each; fraud detection is described internally as "experienced gut feeling supported by spreadsheets"; users pay extra to extend stays. |
| 4. Produce and dispatch | Approved replacement document is produced and sent to nearest embassy or consulate. | Receives approval notification; receives collection location and time; travels to embassy, sometimes hundreds of miles. | Approval email; collection details email; embassy reception. | Passport printed at central secure facility; couriered by secure diplomatic post; embassy logs receipt and prepares collection. | Diplomatic post is occasionally delayed with no real-time tracking; embassy staff spend 15+ minutes per collection on identity re-verification. |
| 5. Collect and travel home | User attends embassy, collects passport, and travels home. Some complications continue. | Attends embassy with proof of ID; collects document; travels to airport; attempts to fly; may face additional border checks. | Embassy collection desk; airline check-in; UK and overseas border control. | Case is closed; user satisfaction survey sent 7 days later with 4% response rate. | Survey is widely ignored, so the service has little signal on long-term outcomes; replacement passports sometimes trigger enhanced checks by some border agencies. |

## Metrics And Signals

- Annual volume: around 80,000 users.
- Phone line average wait: 18 minutes.
- Summer phone wait peak: 165 minutes.
- Photo upload first-attempt rejection: about 30%.
- Identity auto-check flagged cases: about 30%.
- Application completion time: 38 minutes for first-language English users; 71 minutes for others.
- Average wait: 3.5 working days, longer in busy periods.
- Embassy interviews: about 8% of cases.
- Manual photo review: 6 minutes each.
- Embassy collection identity re-verification: 15+ minutes per collection.
- Survey response rate: 4%.
