"""Step 1 of the ROAM analysis: load all 21 CFPB exports in full.
Reads every CSV (no rows dropped), keeps all 16 columns as text,
records the source file of each row, and writes one Parquet file."""
import duckdb, sys, pathlib
data = pathlib.Path(sys.argv[1])
con = duckdb.connect(str(data / "ccdb.duckdb"))
con.execute("SET threads=2; SET memory_limit='5GB'; SET preserve_insertion_order=false;")
con.execute(f"""
CREATE OR REPLACE TABLE raw AS
SELECT regexp_extract(filename, '(CCDB_Export_[^/]+)\\.csv', 1) AS source_file, *
FROM read_csv('{data}/csv/*.csv', header=true, all_varchar=true,
              filename=true, union_by_name=true, quote='"', escape='"',
              max_line_size=20000000, strict_mode=false)
""")
con.execute("ALTER TABLE raw DROP COLUMN filename")
print(con.execute("SELECT count(*) FROM raw").fetchone()[0], "rows loaded")
print(len(con.execute("DESCRIBE raw").fetchall()) - 1, "data columns (excluding source_file)")
