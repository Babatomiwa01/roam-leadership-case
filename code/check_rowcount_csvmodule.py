"""Independent check: count rows and money-transfer rows with Python's csv module
(a different parser from DuckDB) for chosen exports."""
import csv, sys
csv.field_size_limit(10**9)
MT = "Money transfer, virtual currency, or money service"
for path in sys.argv[1:]:
    n = mt = mtn = blk = 0
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            n += 1
            if row["Product"] == MT:
                mt += 1
                if row["Consumer complaint narrative"].strip(): mtn += 1
                if row["Company"] == "Block, Inc.": blk += 1
    print(path.split("/")[-1], "rows", n, "mt", mt, "mt_narr", mtn, "mt_block", blk)
