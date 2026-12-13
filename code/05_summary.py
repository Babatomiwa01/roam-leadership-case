"""Step 3c: build the stored summary that the web page reads (summary.json).
Privacy rule: any group with fewer than 3 complaints is suppressed (value null, flag 'suppressed')."""
import json, csv, sys, pathlib
out = pathlib.Path(sys.argv[1])
F = json.load(open(out / "findings.json"))
def guard(rows, nkey):
    for r in rows:
        if r[nkey] is not None and r[nkey] < 3:
            for k in list(r):
                if k not in (nkey,) and isinstance(r[k], (int, float)): r[k] = None
            r[nkey] = None; r["suppressed"] = "fewer than 3 complaints"
    return rows
RS = json.load(open(out / "rent_stats.json"))
PK = F["peak_day"]
S = {
 "notice": "ROAM is a fictitious Irish rent-payments app. All figures are US complaints about many firms from the CFPB Consumer Complaint Database, not ROAM's customers.",
 "source": {"dataset": "CFPB Consumer Complaint Database, narratives archive (21 exports)",
            "url": "https://www.consumerfinance.gov/foia-requests/foia-electronic-reading-room/cfpb-consumer-complaint-database-narratives-archive/",
            "downloaded": "2026-12-11", "rows_full_file": 17533918, "columns": 16},
 "definitions": {
   "segment": "Product = 'Money transfer, virtual currency, or money service' or its pre-2017 names 'Money transfers', 'Virtual currency'",
   "period": "Date received 2013-01-01 to 2026-06-30 (later complaints still being answered)",
   "closed": "Company response starts with 'Closed' (excludes 'In progress' and 'Untimely response')",
   "relief": "'Closed with monetary relief' or 'Closed with non-monetary relief' (as reported by the firm)",
   "timely": "'Timely response?' = Yes: the firm answered through the CFPB inside the CFPB's deadline. Not the same as a 48-hour ticket target."},
 "prep": F["prep"],
 "hidden_figure": {"all": F["F1_hidden_all"], "excluding_block": F["F1_hidden_excl_block"], "block_only": F["F1_block_only"],
   "filter": "segment AND Date received <= 2026-06-30 AND response LIKE 'Closed%' AND Timely = Yes; share whose response is 'Closed with explanation' or 'Closed'"},
 "by_year": guard(F["by_year"], "closed"),
 "spike_jan_2025": {"monthly": F["monthly_2024_2025"], "peak_day": PK["peak_day"], "peak_day_total": PK["total"], "peak_day_block": PK["block_n"],
   "context": "Day after the CFPB consent order against Block, Inc. (filed 16 January 2025)"},
 "timely_vs_not": {"all": F["F4_timely_vs_not"], "excluding_block": F["F4_timely_vs_not_excl_block"]},
 "issues": guard(F["F5_issue"], "closed"),
 "older_american": guard(F["F6_older"], "closed"),
 "channel": guard(F["F6_channel"], "closed"),
 "firms": guard(F["firms"], "closed"),
 "narratives_by_export": F["narratives_by_export"],
 "rent_landlord": {"narratives_matching": RS["narratives_matching"], "landlord_mentions": RS["landlord_mentions"],
   "closed_with_explanation_pct": RS["closed_with_explanation_pct"], "landlord_payment_not_received": RS["landlord_payment_not_received"],
   "example": dict(zip(["complaint_id", "date", "firm", "response", "timely"], RS["example"]))},
}
(out / "summary.json").write_text(json.dumps(S, indent=1, default=str))
print("summary.json written,", (out/"summary.json").stat().st_size, "bytes; suppressed groups:",
      sum(1 for k in ("by_year","issues","older_american","channel","firms") for r in S[k] if r.get("suppressed")))
