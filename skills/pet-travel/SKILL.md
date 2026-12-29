---
name: pet-travel
description: Use when an animal is part of the trip — "je pars en Thaïlande avec mon chat", "on déménage à l'étranger avec le chien", "quelles compagnies acceptent un chien en cabine ?", "can I fly to Bangkok with my cat", "what does my dog need to enter Japan", "pet-friendly stay for a month". Asks about the animal, the route and the return, looks up each country's entry and re-entry rules on official sources, builds a dated preparation timeline (microchip, rabies vaccine, blood test, certificates, permits, quarantine), filters flights on the airline's pet policy and stays on pet rules and fees, and totals the cost. Also covers the reverse need, a stay with no animals on site (allergy). For a whole trip, start with trip-brief. Also: "viajar con mi perro a Tailandia", "¿qué aerolíneas aceptan gatos en cabina?", "犬を連れてタイに行きたい", "ペットと一緒に飛行機に乗るには", "带猫去泰国需要什么手续", "哪些航空公司可以带宠物进客舱".
---

# Pet travel

An animal changes a trip more than any other constraint: countries set waiting periods counted in months, airlines accept a few animals per flight on some routes only, and most stays say no. The job is to find out **whether and when the trip is possible**, then to turn the rules into dates, flights and stays that fit.

Reply in the user's language. Never book, pay, or contact an airline, a vet, an authority or a host on the user's behalf.

## Step 1 — Brief (ask only what is missing)

| Field | Why it matters |
|---|---|
| **Animal** | species, breed, age, weight, and weight with the carrier. Snub-nosed breeds (pug, bulldog, Persian…) are refused in the hold by many airlines; some countries ban specific breeds |
| **Status** | pet, or trained assistance dog (different airline and entry rules; emotional-support animals are treated as pets by most airlines) |
| **Health record** | microchip (date, ISO 15-digit or not), rabies vaccination dates, rabies antibody blood test if any, pet passport or equivalent — and **in which country each was done**: a vaccine given abroad cannot always be entered in the home country's pet passport, and a new dose restarts the waiting periods |
| **Route** | country the animal lives in now, every country entered — **including layovers** — and how long in each |
| **Return** | does the animal come back, and when? The way home is often the strictest leg |
| **Travel style** | cabin only, hold accepted, cargo accepted; who travels with the animal |
| **Stays** | type of stay per stage (from `trip-brief` or `stay-search`) |
| **Dates** | fixed or flexible — a waiting period may force them to move. Also the dates the owner is away before departure: every vet visit and application must fall when someone can do it |

If the user already has a plan (their own notes, a vet's list, another assistant's answer), take it as the brief and check each claim in Steps 2 to 4 instead of starting over. Say which points you confirmed, which you could not, and which are wrong.

If the user only needs a stay with **no** animals on site (allergy, fear), skip to Step 5.

## Step 2 — Entry rules, from official sources

For each border crossed — outbound, layovers where the animal leaves the transit area, and the return — find the current rule on the **official source**: the destination's veterinary or agriculture authority, and the departure country's export procedure. Entry-rule summaries on blogs and relocation sites go out of date; use them to find the official page, not as the answer. Give the link and the date you read it. When two official pages disagree (a lead time, a document), plan on the stricter one and list the question for the user to put to the authority in writing.

Collect, per country:

- **Identification:** microchip standard, and whether it must be implanted before the rabies vaccine.
- **Rabies:** vaccine validity, waiting period after a first vaccine, and whether an antibody blood test (titer) from an approved laboratory is required — with the wait counted from the blood sample.
- **Other treatments:** other vaccines, parasite treatment and its time window before arrival.
- **Documents:** health certificate (who signs it, official endorsement, how many days before travel it must be issued), import permit (how to apply, earliest and latest application date, validity, and whether vaccine waits count to the application or to departure), advance notice to the arrival airport.
- **Arrival:** airports allowed, animal quarantine office hours, quarantine length and where, fees.
- **Limits:** banned breeds, minimum age, number of animals per person, cabin / hold / cargo-only arrival.

Orientation (official pages read in December 2026), to check every time:

- **Rabies-free or strictly controlled places** require a rabies antibody test and a wait. From a country that is not itself exempt: Japan, 180 days from the blood sample, after two vaccines; Australia, 180 days from the day the laboratory receives the sample, then 10 to 30 days of quarantine; New Zealand, at least 3 months before shipment, then 10 days of quarantine; Singapore, at least 90 days before export; Hawaii, 30 days after a successful test, plus laboratory time. Counting the vaccines, plan from 2–3 months (Hawaii) to 7 months or more (Japan, Australia).
- **EU**, from a non-listed country (Thailand is one): blood sample at least 30 days after the primary vaccine and at least 90 days before the health certificate is issued. The 90 days do not apply to **an animal coming home** if the test was done, with a favourable result recorded in its EU passport, before it left the EU.
- **Great Britain**, from a non-listed country: blood sample at least 30 days after the vaccine, then 3 months from the sample before travel. The [official exemption](https://www.gov.uk/bring-pet-to-great-britain/rabies-blood-tests) covers an animal that was vaccinated, blood tested and given its document (a pet passport, or a Great Britain pet health certificate) **in the EU** before going to the non-listed country. The page mentions no exemption for an animal vaccinated and tested in Great Britain before leaving: plan on the 3 months and have the user ask the authority (APHA). Pets arrive by air as cargo, except assistance dogs and chartered private planes.

If a rule makes the trip impossible on the planned dates, say so first, with the earliest date that works and the alternatives (move the dates, change the order of the stages, leave the animal at home).

## Step 3 — Timeline

Count back from the travel dates and give one dated table: **date → action → who → cost**. Typical order: microchip → rabies vaccine → blood test → wait → import permit → airline booking for the animal → health certificate → official endorsement → flight. Add the steps for the return as a second block, and mark those that must be done **before leaving home** (a blood test done at home before departure often removes the wait on the way back).

Flag every step with a deadline that cannot slip, and the user's vet appointment to book first.

Add the animal's own preparation to the same table:

- **Weight.** Cabin limits count animal and carrier together. If the animal is near the limit, the choice of carrier and a weight target set with the vet decide between cabin and hold — raise it months ahead, not at check-in.
- **Carrier.** Dimensions accepted by the airline chosen in Step 4; leave it open at home weeks before so the animal knows it.
- **Stress and health.** Anything given for the journey is the vet's call, tried at home first. Older animals: a check-up before committing to a long flight.
- **Travel day.** Feeding window, harness for the security check (the animal comes out of the carrier), absorbent pads, originals of every document plus copies, and cash in local currency for fees at the arrival quarantine desk.

## Step 4 — Flights

Run `flight-search` with the pet as a filter. For each candidate airline, read the pet policy on the airline's own site for **that route**:

- cabin, hold, or cargo only; maximum weight (animal + carrier) and carrier dimensions; soft or hard carrier;
- species and breed restrictions, minimum age, temperature embargoes (summer, winter, hot hubs);
- number of animals per flight and per cabin, fee per leg, and how to book (usually by phone after ticketing — **before paying, confirm there is a place for the animal on that flight**);
- rules on codeshares: the operating carrier's policy applies.

Prefer direct flights. With a layover: one ticket, same airline, enough time, and the layover country's transit rule checked in Step 2. Avoid self-transfers. Report per option: flights, price for the travellers, pet fee, cabin or hold, and the booking step.

## Step 5 — Stays

Run `stay-search` with the animal in the brief.

- **With a pet:** keep listings that allow pets (Airbnb: add `pets=1` to the search; Booking: the "Pets allowed" filter), then read the house rules — pet fee (add it to the total), deposit, limits on size, species or number, and "on request" on Booking, which means ask before booking. Condo buildings often ban pets whatever the listing says: flag it for the user to confirm with the host. Check the practical side: floor type, balcony safety, a park or vet within walking distance.
- **With a trained assistance dog:** do not use the pet filters, which hide places that may have to accept the dog, and do not add a pet fee by default. Look up the platform's assistance-animal policy and the country's law on official pages, report what they say about access, fees and proof, and give the user a message to send the host or property before booking. A place that refuses is reported with its reason, not silently dropped.
- **No animals wanted:** read the description, house rules and reviews for a host's animal on site, a shared home, or "pets allowed" (earlier guests' animals matter for allergies). Name what you found; "nothing mentioned" is not "no animals".

## Step 6 — Report

1. **Verdict** — possible on these dates or not, and the one rule that decides it.
2. **Rules per country** — with official links and the date read.
3. **Timeline** — the dated table from Step 3.
4. **Flights and stays** — options that pass the filters.
5. **Cost** — vet, tests, certificates and endorsements, permits, airline fee per leg, carrier, quarantine, pet fees at stays.
6. **To confirm by the user** — with the vet, the airline and the authority: rules change, and the official answer is theirs.

If the trip has a page (see `trip-brief`), add the timeline to its to-do list and the costs to its budget.
