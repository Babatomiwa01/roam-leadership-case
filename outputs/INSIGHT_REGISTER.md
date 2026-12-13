# Insight register, claims tested and checks

> ROAM is a fictitious Irish rent-payments app. Every number here is from US complaints about many firms (CFPB Consumer Complaint Database), **not ROAM's customers**.
> Labels: **Observed** = what the data records · **Claimed** = what a person or an AI said · **Inferred** = what I conclude.

## Definitions and preparation (applied in this order)

| Step | Rule | Rows |
|---|---|---|
| Full file | All 21 exports, nothing dropped, 0 duplicate Complaint IDs | 17,533,918 |
| Segment | Product = "Money transfer, virtual currency, or money service", plus its pre-2017 names "Money transfers" (5,354) and "Virtual currency" (18) | 195,920 |
| Cutoff | Date received on or before 30 June 2026 (complaints after that are still being answered: 916 of the 936 "In progress" cases fall after it) | 189,353 (6,567 excluded) |
| Closed | Company response starts with "Closed" (excludes 20 "In progress" and 415 "Untimely response" inside the cutoff) | 188,918 |

- **Relief** = "Closed with monetary relief" or "Closed with non-monetary relief". **No relief** = "Closed with explanation" or "Closed". Both are what the *firm reported*: an explanation can be the right answer, and relief does not prove the customer was satisfied.
- **Timely** = "Timely response?" = Yes. This records whether the firm answered *through the CFPB within the CFPB's deadline*. It is a stand-in for a speed target, **not** ROAM's 48-hour ticket target.
- Code: `code/03_findings.py` (findings), `code/04_narratives.py` (narrative search), `code/05_summary.py` (summary.json). Column meanings: `outputs/DATA_DICTIONARY.md`. All figures below come from `outputs/findings.json`.

---

## Findings

### F1. The hidden figure: on time, but no relief
- **Question:** Of the complaints a firm answered on time, how many were closed with no relief?
- **Answer:** **167,820 of 186,115 (90.2%)**. Excluding Block, Inc.: **113,927 of 132,199 (86.2%)**. Block alone: 53,893 of 53,916 (99.96%).
- **File and filter:** all 21 exports · segment · Date received ≤ 2026-06-30 · response LIKE 'Closed%' · Timely = Yes · share with response 'Closed with explanation' or 'Closed'.
- **Check:** recomputed independently with pandas from the raw CSVs (Check 3): identical.
- **Label:** Observed (as reported by firms).
- **What it changes:** A speed dashboard shows "98.5% answered on time". It hides that 9 in 10 of those customers got nothing back. This is the figure `app.html` must show the Head of Customer Operations.
- **Carries to Ireland?** **Partly.** That "closed" and "fixed" are different things is about how firms behave, so the pattern can apply to an Irish firm. The exact percentage does not transfer: it depends on US firms and the CFPB's process.

### F2. A misleading average, corrected (two ways)
- **Question:** Does "98.5% answered on time" describe how customers were treated? And is the overall relief rate a fair average?
- **Answer:** On-time rate **98.5%**, relief rate **9.8%**. The relief average is itself dragged down by one firm: excluding Block it is **13.7%**. In 2025 the gap is biggest: **3.9%** overall vs **7.9%** without Block.
- **File and filter:** as F1, grouped by year and by Company = 'Block, Inc.'.
- **Check:** pandas recomputation (Check 3) matches the with/without-Block shares.
- **Label:** Observed.
- **What it changes:** One average hides two things: the speed measure says nothing about outcomes, and one large firm can move any segment figure. Every figure on the page is shown **with and without Block**.
- **Carries to Ireland?** **Yes, as a method.** Any Irish complaints figure can be dominated by one large firm; the specific numbers do not transfer.

### F3. Only scale shows this: the 17 January 2025 surge
- **Question:** How do complaint volumes move over time?
- **Answer:** Late 2024 ran at about 1,300–1,750 money-transfer complaints a month (Sep–Dec 2024: 1,316 to 1,731). **January 2025: 49,743**, of which 30,466 were about Block. On a single day, **17 January 2025, 14,490 complaints arrived (12,644 about Block)**, the day after the CFPB's consent order against Block was filed (16 January 2025).
- **File and filter:** segment · grouped by month and day of Date received.
- **Check:** the peak day is computed by the code (`code/03_findings.py` → `peak_day`), not typed in; monthly totals agree with the per-export counts in `prep_counts.csv` (export 9: 55,871 rows, 33,863 Block).
- **Label:** The counts are Observed. That the order *caused* the surge is **Inferred** from timing only.
- **What it changes:** Dissatisfaction was there before the regulator acted. Customers spoke once there was a visible route. This supports giving tenants a voice route at ROAM *before* a crisis.
- **Carries to Ireland?** **Can't tell.** It depends on US publicity and CFPB redress.

### F4. Is relief rarer when firms answer on time? (the reversing test)
- **Question:** My proposal said the recommendation would reverse if relief is no rarer when complaints are answered on time.
- **Answer:** Relief is **not** rarer when on time. It is more common: **9.8%** on time vs **6.6%** not on time (13.8% vs 8.2% excluding Block). The not-on-time group is small (2,803 closed).
- **File and filter:** as F1, split by Timely.
- **Check:** pandas recomputation (Check 3) reproduces the on-time group.
- **Label:** Observed.
- **What it changes:** **This meets the reversing condition as I wrote it.** The data does not show speed *causing* worse outcomes. It shows speed is *blind* to outcomes (F1, F5). So the recommendation changes from "replace the speed target" to "**keep speed, and measure tenant-confirmed resolution alongside it**". The brief allows "instead of, or alongside".
- **Carries to Ireland?** **Can't tell.** The CFPB deadline is not a 48-hour target, and the late group is small.

### F5. Speed cannot tell good firms from bad ones
- **Question:** Do firms that answer on time give more relief?
- **Answer:** For the six largest firms, the on-time rate sits between **98.6% and 100%**, while relief ranges from **0.0%** (Block, Inc.: 27 of 54,490; Early Warning Services, the company behind Zelle: 0 of 22,362) to **31.6%** (PayPal). The largest issue, "Other transaction problem" (70,433 closed), has the **lowest** relief (4.4%) and the **highest** on-time rate (99.4%).
- **File and filter:** as F1, grouped by Company (top 6 by volume) and by Issue (top 8).
- **Check:** firm totals reconcile with F1 (Block 54,490 + others 134,428 = 188,918).
- **Label:** Observed.
- **What it changes:** A board looking only at speed would rate Block and PayPal the same. This is the core argument for an outcome measure.
- **Carries to Ireland?** **Partly.** The point that a speed metric cannot separate firms is general. The firm figures are US-specific.

### F6. Older customers: different channel, different outcome (accessibility point)
- **Question:** Do complaints tagged "Older American" differ?
- **Answer:** 11,946 closed complaints. **14.6%** came in by phone vs **4.0%** for everyone else (about 3.6 times as often). Relief: 15.1% vs 9.4%.
- **File and filter:** as F1, Tags contains 'Older American'.
- **Check:** recomputed independently with pandas from the raw CSVs (`code/check_f6_f7_pandas.py`): 1,746 of 11,946 by phone (14.6%) vs 7,154 of 176,972 (4.0%). Identical.
- **Label:** Observed. That older customers *prefer* phone is **Inferred** from the channel they used.
- **What it changes:** **Build:** ROAM's voice route offers a "call me back" or human option next to the online form, not a chatbot only.
- **Carries to Ireland?** **Plausibly**, as a pattern about age and channel. I have no Irish figure, so this stays Inferred.

### F7. The tenant in their own words
- **Question:** Do any complaints describe paying rent or a landlord?
- **Answer:** **1,522** money-transfer narratives mention rent, a landlord, a property manager or a roommate. **544** mention a landlord. **86.3%** of the 1,522 were closed with explanation. **108** describe a landlord payment that was not received.
- **Example (Claimed, consumer's words):** Complaint **21466824** (22 April 2026, PNC Bank N.A., closed with explanation, timely = Yes): the consumer sent a payment *"to my landlord, but the recipient never received the funds"*; the bank denied the dispute *"without resolving where the funds went."*
- **File and filter:** `code/04_narratives.py`, regex on Consumer complaint narrative, all 21 exports; counts in `outputs/rent_stats.json`, list in `outputs/rent_narratives_sample.csv`.
- **Check:** recounted independently with pandas and Python's own `re` module (`code/check_f6_f7_pandas.py`): 1,522 matching, 544 mentioning a landlord, 86.3% closed with explanation. Identical.
- **Label:** Claimed (the consumer's words); counts Observed.
- **What it changes:** The external stakeholder's need (proof that the payment arrived, and a person who traces it) now comes from a located complaint, not only inference.
- **Carries to Ireland?** **Yes, in kind.** "I paid, the landlord says he didn't get it" is the same dispute ROAM would face. US bank rules differ.

---

## Three claims tested against the data

| # | Claim and source | Verdict | What settles it |
|---|---|---|---|
| C1 | **Regulator:** CFPB consent order against Block, Inc. (2025-CFPB-0001, filed 16 Jan 2025), para 26, p. 18: "“Pushback” macros essentially told consumers there was nothing more Respondent could do and the case would be closed, even though Respondent failed to address the issue at all." Full quotes: `outputs/CASE_BLOCK_QUOTES.md`. | **Holds, for what the data can see** | Block closed 54,490 money-transfer complaints and reported relief on **27 (0.05%)**, vs **13.7%** for all other firms. Outside the January–February 2025 surge it is still **0.13%** (20,627 closed). The data cannot see the macros themselves, only the outcomes. |
| C2 | **AI (Claude, in this project's chat, 10 Dec 2026):** "Only the files after early 2025 are nearly empty" of customer narratives. | **Does not hold** | Narratives stay at **44–69%** of money-transfer complaints in every export from March 2025 to June 2026. They fall to **22.5%** in July 2026 and **0%** in August 2026. **What it changes:** I can quote narratives up to June 2026, not only up to February 2025 as my proposal said. |
| C3 | **Lecturer's note on my proposal:** in the August 2026 export, one complaint in 667,140 has a narrative. | **Holds** | Export 21: **1** of **667,140** rows has a narrative (0 of 3,093 money-transfer rows). |

## Three checks of the numbers that matter

| # | Check | Independent of the main tool? | Result |
|---|---|---|---|
| K1 | Row, money-transfer, narrative and Block counts for exports 1, 9 and 21 recounted with Python's `csv` module (`code/check_rowcount_csvmodule.py`) | **Yes** (different parser from DuckDB) | All 12 numbers match exactly |
| K2 | Against a trusted published figure: the lecturer's counts for January–February 2025 (55,871 money-transfer complaints, 46,258 with narrative, 33,863 Block) | **Yes** (outside source) | All three match |
| K3 | Hidden figure recomputed from the raw CSVs with pandas (`code/check_hidden_figure_pandas.py`) | **Yes** (different engine and code path) | 90.2% and 86.2% reproduced; every count identical |
| K4 | F6 and F7 recomputed from the raw CSVs with pandas and Python `re` (`code/check_f6_f7_pandas.py`) | **Yes** | All five numbers identical |
| K5 | Rebuilt `summary.json` after removing every typed-in number from `code/05_summary.py` (13 Dec 2026) | No (same pipeline) | 0 differences from the published file |

## What the data cannot tell me (and that matters to the decision)

- **Whether the problem was actually fixed.** "Relief" and "explanation" are what the firm reported.
- **Whether the customer was satisfied.** There is no field for customer confirmation and no dispute field (16 columns).
- **Whether a human or a chatbot handled the case.** The "named human" half of my decision rests on the Block case, not on this data.
- **Anything about Irish customers, ROAM's 48-hour target, landlords' side of the story, or what support staff felt under their targets.**
- **Why** firms chose "explanation" over relief.
