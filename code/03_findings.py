"""Step 3: findings on the money-transfer segment.
Definitions (also in INSIGHT_REGISTER.md):
  SEGMENT  Product in the current name + its pre-2017 names.
  CUTOFF   Date received <= 2026-06-30 (later complaints are still being answered).
  CLOSED   Company response starts with 'Closed' (excludes 'In progress', 'Untimely response').
  RELIEF   'Closed with monetary relief' or 'Closed with non-monetary relief'.
  NO RELIEF 'Closed with explanation' or 'Closed' (firm-reported; not proof of failure).
  TIMELY   'Timely response?' = 'Yes' (answered via the CFPB inside its deadline; NOT a 48-hour target).
Writes outputs/findings.json."""
import duckdb, json, sys, pathlib
data, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
con = duckdb.connect(str(data / "ccdb.duckdb"), read_only=True)
con.execute("""CREATE TEMP VIEW seg AS SELECT *,
  "Company response to consumer" AS resp,
  "Company response to consumer" LIKE 'Closed%' AS closed,
  "Company response to consumer" IN ('Closed with monetary relief','Closed with non-monetary relief') AS relief,
  "Timely response?"='Yes' AS timely,
  Company='Block, Inc.' AS block,
  substr("Date received",1,4) AS yr,
  coalesce(Tags,'') LIKE '%Older American%' AS older,
  nullif(trim("Consumer complaint narrative"),'') IS NOT NULL AS has_narr
FROM raw WHERE Product IN ('Money transfer, virtual currency, or money service','Money transfers','Virtual currency')""")
one = lambda s: con.execute(s).fetchone()
rows = lambda s: [dict(zip([d[0] for d in con.description], r)) for r in con.execute(s).fetchall()]
R = {}
# Preparation counts
R["prep"] = dict(
  segment_rows=one("SELECT count(*) FROM seg")[0],
  after_cutoff_excluded=one("SELECT count(*) FROM seg WHERE \"Date received\">'2026-06-30'")[0],
  within_cutoff=one("SELECT count(*) FROM seg WHERE \"Date received\"<='2026-06-30'")[0],
  in_progress_within_cutoff=one("SELECT count(*) FROM seg WHERE \"Date received\"<='2026-06-30' AND resp='In progress'")[0],
  untimely_response_within_cutoff=one("SELECT count(*) FROM seg WHERE \"Date received\"<='2026-06-30' AND resp='Untimely response'")[0],
  closed_within_cutoff=one("SELECT count(*) FROM seg WHERE \"Date received\"<='2026-06-30' AND closed")[0])
base = "FROM seg WHERE \"Date received\"<='2026-06-30' AND closed"
def share(where=""):
    n, t, tr, r = one(f"SELECT count(*), sum(timely::INT), sum((timely AND relief)::INT), sum(relief::INT) {base} {where}")
    return dict(closed=n, timely=t, timely_pct=round(100*t/n,1), relief=r, relief_pct=round(100*r/n,1),
                timely_closed=t, timely_no_relief=t-tr, hidden_pct=round(100*(t-tr)/t,1))
# F1 hidden figure
R["F1_hidden_all"] = share(); R["F1_hidden_excl_block"] = share("AND NOT block"); R["F1_block_only"] = share("AND block")
# F2/F3 by year, with and without Block
R["by_year"] = rows(f"""SELECT yr, count(*) closed, sum(block::INT) block_rows,
  round(100*avg(relief::INT),1) relief_pct, round(100*avg(timely::INT),1) timely_pct,
  round(100*avg(CASE WHEN NOT block THEN relief::INT END),1) relief_pct_excl_block {base} GROUP BY 1 ORDER BY 1""")
# Monthly volume around the Jan-Feb 2025 spike
R["monthly_2024_2025"] = rows("""SELECT substr("Date received",1,7) m, count(*) n, sum(block::INT) block FROM seg
  WHERE "Date received" BETWEEN '2024-09-01' AND '2025-06-30' GROUP BY 1 ORDER BY 1""")
# Peak single day in the January-February 2025 surge (computed, not typed)
R["peak_day"] = rows("""SELECT "Date received" AS peak_day, count(*) AS total, sum(block::INT) AS block_n FROM seg
  WHERE "Date received" BETWEEN '2025-01-01' AND '2025-02-28' GROUP BY 1 ORDER BY 2 DESC LIMIT 1""")[0]
# F4 timely vs not timely (reversing-finding test)
R["F4_timely_vs_not"] = rows(f"""SELECT timely, count(*) closed, sum(relief::INT) relief, round(100*avg(relief::INT),1) relief_pct {base} GROUP BY 1 ORDER BY 1 DESC""")
R["F4_timely_vs_not_excl_block"] = rows(f"""SELECT timely, count(*) closed, round(100*avg(relief::INT),1) relief_pct {base} AND NOT block GROUP BY 1 ORDER BY 1 DESC""")
# F5 issues (top 8 by volume)
R["F5_issue"] = rows(f"""SELECT Issue, count(*) closed, round(100*avg(relief::INT),1) relief_pct, round(100*avg(timely::INT),1) timely_pct {base} GROUP BY 1 ORDER BY 2 DESC LIMIT 8""")
# F6 Older American and channel
R["F6_older"] = rows(f"""SELECT older, count(*) closed, round(100*avg(relief::INT),1) relief_pct,
  round(100*avg(("Submitted via"='Phone')::INT),1) phone_pct {base} GROUP BY 1 ORDER BY 1 DESC""")
R["F6_channel"] = rows(f"""SELECT "Submitted via" via, count(*) closed, round(100*avg(relief::INT),1) relief_pct {base} GROUP BY 1 ORDER BY 2 DESC""")
# Firms (for the Block claim)
R["firms"] = rows(f"""SELECT Company, count(*) closed, round(100*avg(relief::INT),1) relief_pct, round(100*avg(timely::INT),1) timely_pct {base} GROUP BY 1 ORDER BY 2 DESC LIMIT 6""")
# Narratives by export (whole segment, no cutoff)
R["narratives_by_export"] = rows("""SELECT source_file, count(*) n, sum(has_narr::INT) with_narr, round(100*avg(has_narr::INT),1) pct
  FROM seg GROUP BY 1 ORDER BY CAST(regexp_extract(source_file,'CCDB_Export_(\\d+)_',1) AS INT)""")
R["all_rows_with_narrative_aug2026"] = one("""SELECT sum((nullif(trim("Consumer complaint narrative"),'') IS NOT NULL)::INT) FROM raw WHERE source_file='CCDB_Export_21_August_2026'""")[0]
(out/"findings.json").write_text(json.dumps(R, indent=1, default=str))
for k, v in R.items(): print(k, json.dumps(v, default=str)[:1500])
