# ROAM leadership case

Final Project for H9LOCHFFT (Leadership, Organisational Culture and Human Factors in FinTech), National College of Ireland, 2026/27.

> **ROAM is a fictitious Irish rent-payments app.** A CRO search on 10 December 2026 found no registered company of that name. All figures come from US complaints about many payment firms in the CFPB Consumer Complaint Database. **They are not ROAM's customers.**

## The decision

I write as ROAM's Head of Customer Operations. The board is asked to approve one package:

1. Make **tenant-confirmed resolution** the main support measure.
2. Keep the **48-hour response** as a minimum standard, not the target the team is judged on.
3. Send every **payment dispute** ("I paid, the landlord says it never arrived") to a named person within 48 hours, not automated chat.

The key evidence: of money-transfer complaints that firms answered on time, **90.2%** were closed with no relief reported (86.2% excluding Block, Inc.).

## Pages

- [`index.html`](index.html): landing page for tenants.
- [`app.html`](app.html): decision view for the Head of Customer Operations, including the tenant concern route (simulated, stored in the browser only).

Both pages read every number from [`outputs/summary.json`](outputs/summary.json); neither reads raw rows.

## Repository

| Path | What it holds |
| --- | --- |
| `HUNCH.md` | The hunch, written before any analysis and never edited |
| `code/` | Analysis code, in the order it runs (01 to 05), plus three independent checks |
| `outputs/DATA_SOURCE.md` | Dataset record: publisher, links to all 21 files, licence line, download date, row and column counts, preparation steps |
| `outputs/DATA_DICTIONARY.md` | What each of the 16 columns means and which ones the analysis uses |
| `outputs/INSIGHT_REGISTER.md` | Findings, the three claims tested, the checks, and what the data cannot tell |
| `outputs/CASE_BLOCK_QUOTES.md` | The published case (CFPB consent order against Block, Inc.) quoted from its primary source |
| `outputs/IRISH_SOURCES.md` | Irish context: Central Bank complaint rules, rent-book rules, and an FSPO decision, quoted with locations |
| `outputs/TEST_LOG.md` | Six tests of the live build, expected answers worked out first, plus errors found and fixed |
| `outputs/summary.json` | The stored summary the pages read |
| `outputs/prep_counts.csv`, `outputs/findings.json`, `outputs/rent_stats.json`, `outputs/rent_narratives_sample.csv`, `outputs/sha256.txt` | Supporting outputs |
| `ai-log/` | AI working sessions |
| `dead-ends/` | Approaches tried and dropped |
| `human-traces/` | Photos of handwritten notes, 8–13 Dec 2026 |

## Human traces

Photos of my handwritten notes, written on 8, 12–13 and 11–13 December 2026.

Note: the original photos were HEIC, which doesn't display on GitHub, so I converted them to PNG by taking screenshots on 14 December. The file dates show 14 December, but the dates in the file names and on each page are when the notes were written.

![Notes 8 December](human-traces/notes-8-dec.png)

![Notes 12–13 December](human-traces/notes-12-13-dec.png)

![Notes 11–13 December](human-traces/notes-11-13-dec.png)

## Re-running the analysis

The raw data (8.7 GB unzipped) is not stored here. To reproduce:

1. Download the 21 zip files listed in `outputs/DATA_SOURCE.md` into `data/`, check them against `outputs/sha256.txt`, and unzip them into `data/csv/`.
2. `pip install duckdb pandas`
3. Run, in order:
   ```
   python code/01_load.py data
   python code/02_prep_counts.py data outputs
   python code/03_findings.py data outputs
   python code/04_narratives.py data outputs
   python code/05_summary.py outputs
   ```
4. Independent checks: `python code/check_rowcount_csvmodule.py data/csv/<file>.csv`, `python code/check_hidden_figure_pandas.py data/csv` and `python code/check_f6_f7_pandas.py data/csv`.

## Source and licence

[CFPB Consumer Complaint Database, narratives archive](https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/), downloaded 11 December 2026. The CFPB states: "All complaint data we publish is freely available for anyone to use, analyze, and build on."
