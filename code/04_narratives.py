"""Step 3b: search money-transfer narratives for rent / landlord complaints.
Writes outputs/rent_narratives_sample.csv (Complaint ID, date, firm, response, first 600 chars)."""
import duckdb, sys, pathlib, json
data, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
con = duckdb.connect(str(data / "ccdb.duckdb"), read_only=True)
SEG = "Product IN ('Money transfer, virtual currency, or money service','Money transfers','Virtual currency')"
N = '"Consumer complaint narrative"'
pat = r"(?i)\b(my rent|rent payment|paid (my )?rent|pay(ing)? (my )?rent|the rent|landlord|property manager|apartment complex|roommate|housemate)\b"
con.execute(f"""CREATE TEMP VIEW hits AS SELECT "Complaint ID" id, "Date received" d, Company, "Company response to consumer" resp,
  "Timely response?" timely, Tags, {N} txt FROM raw WHERE {SEG} AND regexp_matches({N}, '{pat}')""")
print("narratives mentioning rent/landlord/roommate:", con.execute("SELECT count(*) FROM hits").fetchone()[0])
print("with 'landlord':", con.execute(r"SELECT count(*) FROM hits WHERE regexp_matches(txt,'(?i)\blandlord\b')").fetchone()[0])
print("by response:", con.execute("SELECT resp, count(*), round(100*count(*)/sum(count(*)) over(),1) FROM hits GROUP BY 1 ORDER BY 2 DESC").fetchall())
# landlord + payment not received / dispute
q = r"""SELECT id, d, Company, resp, timely, coalesce(Tags,'') tags, substr(regexp_replace(txt,'\s+',' ','g'),1,600) excerpt FROM hits
 WHERE regexp_matches(txt,'(?i)\blandlord\b') AND regexp_matches(txt,'(?i)(never received|did not receive|didn''t receive|not received|says? (he|she|they) (never|did not|didn''t) (get|receive))')
 ORDER BY d DESC"""
df = con.execute(q).df()
print("landlord + 'not received' narratives:", len(df))
df.to_csv(out/"rent_narratives_sample.csv", index=False)
stats = dict(
  narratives_matching=con.execute("SELECT count(*) FROM hits").fetchone()[0],
  landlord_mentions=con.execute(r"SELECT count(*) FROM hits WHERE regexp_matches(txt,'(?i)\blandlord\b')").fetchone()[0],
  closed_with_explanation_pct=con.execute("SELECT round(100*avg((resp='Closed with explanation')::INT),1) FROM hits").fetchone()[0],
  landlord_payment_not_received=len(df),
  example=con.execute("SELECT id, d, Company, resp, timely FROM hits WHERE id='21466824'").fetchone())
(out/"rent_stats.json").write_text(json.dumps(stats, indent=1, default=str))
print("rent_stats:", stats)
for _, r in df.head(8).iterrows(): print("\n---", r.id, r.d, r.Company, "|", r.resp, "| timely", r.timely, "|", r.tags, "\n", r.excerpt)
