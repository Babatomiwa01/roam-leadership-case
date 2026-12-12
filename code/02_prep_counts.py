"""Step 2: preparation counts per export (rows, duplicates, money-transfer segment,
narratives, In progress, Block share). Writes outputs/prep_counts.csv."""
import duckdb, sys, pathlib
data = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
con = duckdb.connect(str(data / "ccdb.duckdb"), read_only=True)
print(con.execute("""SELECT Product, count(*) n FROM raw WHERE Product ILIKE '%money%' OR Product ILIKE '%virtual%' GROUP BY 1 ORDER BY 2 DESC""").fetchall())
MT = "Money transfer, virtual currency, or money service"
q = f"""
SELECT source_file,
  count(*) AS rows_all,
  count(DISTINCT "Complaint ID") AS distinct_ids,
  sum(CASE WHEN Product='{MT}' THEN 1 ELSE 0 END) AS mt_rows,
  sum(CASE WHEN Product='{MT}' AND nullif(trim("Consumer complaint narrative"),'') IS NOT NULL THEN 1 ELSE 0 END) AS mt_with_narrative,
  sum(CASE WHEN Product='{MT}' AND "Company response to consumer"='In progress' THEN 1 ELSE 0 END) AS mt_in_progress,
  sum(CASE WHEN Product='{MT}' AND Company='Block, Inc.' THEN 1 ELSE 0 END) AS mt_block,
  min("Date received") AS first_date, max("Date received") AS last_date
FROM raw GROUP BY 1
ORDER BY CAST(regexp_extract(source_file,'CCDB_Export_(\\d+)_',1) AS INT)"""
df = con.execute(q).df()
df.to_csv(out/"prep_counts.csv", index=False)
import pandas as pd; pd.set_option("display.width", 250); pd.set_option("display.max_columns", 20)
print(df.to_string(index=False))
print("TOTAL", df[["rows_all","mt_rows","mt_with_narrative","mt_in_progress","mt_block"]].sum().to_dict())
print("Distinct Complaint IDs overall:", con.execute('SELECT count(DISTINCT "Complaint ID") FROM raw').fetchone()[0])
print("Companies like Block:", con.execute("SELECT Company, count(*) FROM raw WHERE Company ILIKE '%block%' GROUP BY 1 ORDER BY 2 DESC LIMIT 5").fetchall())
