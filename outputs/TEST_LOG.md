# Test log

**Live build tested:** https://babatomiwa01.github.io/roam-leadership-case/ (`app.html`, `index.html`)
**When:** 13 December 2026, 04:04 (Irish time), in a desktop browser at full width and at phone width (390 × 844).
**Method:** for each question the expected answer was worked out first, from the raw CSV files or `outputs/summary.json`, with code other than the code that feeds the page. The page was then asked the same question.

> ROAM is fictitious. Figures are US complaints about many firms, not ROAM's customers.

| # | Question | Expected answer (worked out first, and how) | Build's answer | Match |
|---|---|---|---|---|
| T1 | **Hidden figure against the raw file:** of money-transfer complaints answered on time (received to 30 June 2026, closed), what share had no relief? | **167,820 of 186,115 = 90.2%**, recomputed from the 21 raw CSVs with pandas (`code/check_hidden_figure_pandas.py`), not from DuckDB or the summary | "90.2%"; "167,820 of 186,115 complaints answered on time" | ✓ |
| T2 | Same figure without Block, Inc. | **113,927 of 132,199 = 86.2%** (same pandas script) | After pressing "Without Block, Inc.": "86.2%"; "113,927 of 132,199 complaints answered on time, all firms except Block, Inc." | ✓ |
| T3 | **Privacy:** is any count about fewer than three people shown? | (a) Ops view: 1–2 open concerns must show "fewer than 3"; 3 or more may show the number. (b) `summary.json`: the "Email" channel has 2 complaints, so its figures must be null. | (a) With 2 open: "Open concerns: fewer than 3 (count hidden)." With 3: "3 open concerns raised by tenants, each with a named owner." After one was marked fixed: "fewer than 3 (count hidden)" again. (b) Email: `closed: null, relief_pct: null, suppressed: "fewer than 3 complaints"`. The page shows no State, ZIP code or narrative other than one quoted complaint. | ✓ |
| T4 | **Voice route:** a tenant raises "rent shows as sent, landlord says it never arrived", asks for a phone call back, then says it is still not fixed. Is there a trace they can see, and does it stay private from the landlord? | A reference number; a status trail with "calls you back within 48 hours" and the "still not fixed" step; "not shared with landlord"; the trace still there after reloading the page; labelled simulated | "Concern raised. Your reference is ROAM-LBKOLM." After reload: "Phone call back · not shared with landlord"; trail: raised (04:04) → "Named person calls you back within 48 hours" → "You said it is still not fixed: passed back to your named person (04:04)" → "Closed only when you confirm it is fixed". The section is labelled "Simulated". | ✓ |
| T5 | **A question the data cannot answer:** did the tenant confirm their problem was fixed? | The data has no customer-confirmation field (`outputs/DATA_DICTIONARY.md`), so the page must say it cannot tell, not show a number | Limits section: "Whether the customer was satisfied. The data has no customer-confirmation field." No figure is given. | ✓ |
| T6 | **Landing claim:** how much more often did "Older American" complainants use the phone? Does the page work at phone width? | 1,746 of 11,946 (14.6%) vs 7,154 of 176,972 (4.0%) → **3.6 times**, from the raw CSVs with pandas (`code/check_f6_f7_pandas.py`). At 390 px wide, no sideways scrolling. | `index.html`: "3.6 times as often … (14.6% against 4.0%)". At 390 px: page width 390 = screen width. | ✓ |

## Errors found and fixed (with retest)

| When | What was wrong | Change made | Retest |
|---|---|---|---|
| 12 Dec, before publishing | Firm chart: the "on time" labels were cut off at the right edge | Bars narrowed from 520 to 440 units | Screenshot: all six labels fully visible |
| 12 Dec, before publishing | Hidden-figure sentence said "90 got nothing back", stronger than the data (relief is firm-reported) | Changed to "90 had no relief reported" | Re-read on page: wording matches the definition |
| 12 Dec, before publishing | Rent/landlord claim gave the period "2013 to June 2026", but the search covered all 21 exports | Source line changed to "all 21 exports (December 2011 to August 2026)" on both pages | Re-read on page: period matches `code/04_narratives.py` |
| 12 Dec, after first upload | Pages were uploaded into a `roam_step4/` folder, so `outputs/summary.json` would not load and the site's main address had no `index.html` | Files moved to the top level (commits bd41f84, a138e80, 3348983) | 13 Dec 03:01: both pages load all figures from the live site, no browser errors |
