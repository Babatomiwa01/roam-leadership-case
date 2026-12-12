"""Independent check of the hidden figure: re-read the 21 raw CSVs with pandas
(a different engine from DuckDB) and recompute the same shares."""
import pandas as pd, glob, sys
SEG = {"Money transfer, virtual currency, or money service", "Money transfers", "Virtual currency"}
RELIEF = {"Closed with monetary relief", "Closed with non-monetary relief"}
cols = ["Date received", "Product", "Company", "Company response to consumer", "Timely response?"]
parts = []
for f in sorted(glob.glob(sys.argv[1] + "/*.csv")):
    for ch in pd.read_csv(f, usecols=cols, dtype=str, chunksize=1_000_000):
        parts.append(ch[ch["Product"].isin(SEG)])
d = pd.concat(parts)
print("segment rows", len(d))
d = d[(d["Date received"] <= "2026-06-30") & d["Company response to consumer"].str.startswith("Closed", na=False)]
for label, x in [("all", d), ("excl Block", d[d["Company"] != "Block, Inc."])]:
    t = x[x["Timely response?"] == "Yes"]
    nr = (~t["Company response to consumer"].isin(RELIEF)).sum()
    print(f"{label}: closed {len(x)}, timely {len(t)} ({100*len(t)/len(x):.1f}%), timely without relief {nr} ({100*nr/len(t):.1f}%)")
