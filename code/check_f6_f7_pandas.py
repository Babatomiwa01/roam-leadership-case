"""Independent check of F6 (Older American phone share) and F7 (rent/landlord narratives):
re-read the raw CSVs with pandas and Python's own `re` module (not DuckDB)."""
import pandas as pd, glob, re, sys
SEG = {"Money transfer, virtual currency, or money service", "Money transfers", "Virtual currency"}
cols = ["Date received", "Product", "Tags", "Submitted via", "Company response to consumer", "Consumer complaint narrative"]
parts = []
for f in sorted(glob.glob(sys.argv[1] + "/*.csv")):
    for ch in pd.read_csv(f, usecols=cols, dtype=str, chunksize=1_000_000):
        parts.append(ch[ch["Product"].isin(SEG)])
d = pd.concat(parts)
c = d[(d["Date received"] <= "2026-06-30") & d["Company response to consumer"].str.startswith("Closed", na=False)]
older = c["Tags"].fillna("").str.contains("Older American")
for label, g in [("Older American", c[older]), ("Everyone else", c[~older])]:
    print(f"F6 {label}: closed {len(g)}, by phone {(g['Submitted via']=='Phone').sum()} ({100*(g['Submitted via']=='Phone').mean():.1f}%)")
pat = re.compile(r"\b(my rent|rent payment|paid (my )?rent|pay(ing)? (my )?rent|the rent|landlord|property manager|apartment complex|roommate|housemate)\b", re.I)
n = d["Consumer complaint narrative"].fillna("")
hit = n.apply(lambda t: bool(pat.search(t)))
h = d[hit]
print("F7 narratives matching:", int(hit.sum()))
print("F7 mentioning landlord:", int(n[hit].str.contains(r"\blandlord\b", case=False, regex=True).sum()))
print(f"F7 closed with explanation: {100*(h['Company response to consumer']=='Closed with explanation').mean():.1f}%")
