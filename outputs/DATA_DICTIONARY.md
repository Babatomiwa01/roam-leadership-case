# Data dictionary

**Dataset:** CFPB Consumer Complaint Database, narratives archive (21 exports, 17,533,918 rows, 16 columns).
**Field descriptions:** from the CFPB's field reference, https://www.consumerfinance.gov/complaint/data-use/ (read 13 December 2026). The narrative column is not described on that page; its description below is from what the data shows.
**Counts in the last column:** the project's segment (money transfer, virtual currency or money service, including the pre-2017 names): 195,920 rows. Code: `code/02_prep_counts.py`, `code/03_findings.py`.

> ROAM is fictitious. These are US complaints about many firms, not ROAM's customers.

| # | Column | What it records (CFPB) | Used in this project? | Values in the segment |
|---|---|---|---|---|
| 1 | Date received | Date the CFPB received the complaint | Yes: period, cutoff (≤ 30 June 2026), year and month trends, the 17 January 2025 peak | 2013 to August 2026 |
| 2 | Product | Product type the consumer identified | Yes: defines the segment | "Money transfer, virtual currency, or money service" 190,548; "Money transfers" 5,354; "Virtual currency" 18 |
| 3 | Sub-product | Sub-product type the consumer identified | No | |
| 4 | Issue | Issue the consumer identified | Yes: F5 (relief by issue) | 20 distinct issues |
| 5 | Sub-issue | Sub-issue the consumer identified | No | |
| 6 | Consumer complaint narrative | The consumer's own written description. Optional; present only where published | Yes: F7 (rent/landlord search), the tenant quote, narrative counts per export (claims C2, C3) | 123,518 with text; 72,402 empty |
| 7 | Company public response | The company's optional public response, chosen from a preset list | No | Mostly empty (168,121) |
| 8 | Company | Company the complaint is about | Yes: with/without Block, Inc.; F5 firm comparison | 1,138 distinct companies |
| 9 | State | State of the consumer's mailing address | No (not needed; finer slices raise the small-group risk) | 9,975 empty |
| 10 | ZIP code | Mailing ZIP code, may be truncated or blank | No (privacy) | |
| 11 | Tags | Labels such as "Older American" or "Servicemember" | Yes: F6 accessibility point | Older American 10,136; Servicemember 11,720; both 2,439; none 171,625 |
| 12 | Submitted via | How the complaint was submitted | Yes: F6 (phone share) | Web 182,631; Phone 9,134; Referral 3,095; Postal mail 928; Fax 130; Email 2 |
| 13 | Date sent to company | Date the CFPB sent the complaint to the company | No | |
| 14 | Company response to consumer | How the company responded | Yes: defines **closed** and **relief** (the hidden figure) | Closed with explanation 175,063; Closed with monetary relief 12,038; Closed with non-monetary relief 7,374; In progress 936; Untimely response 447; Closed 62 |
| 15 | Timely response? | Whether the company responded on time (Yes/No): answered through the CFPB within the CFPB's deadline. **Not** ROAM's 48-hour target | Yes: stand-in for a speed measure (F1, F2, F4, F5) | Yes 192,616; No 3,304 |
| 16 | Complaint ID | Unique identification number for the complaint | Yes: deduplication (0 duplicates), quoting a complaint (21466824) | Unique for all 17,533,918 rows |

## Terms used in the analysis

| Term | Definition |
|---|---|
| Segment | Product is one of the three names in row 2 |
| Cutoff | Date received on or before 30 June 2026; later complaints are still being answered |
| Closed | Company response starts with "Closed" |
| Relief | "Closed with monetary relief" or "Closed with non-monetary relief", as reported by the firm |
| No relief | "Closed with explanation" or "Closed". Firm-reported; an explanation can be the right answer |
| On time | Timely response? = Yes |

## What the CFPB does not publish

Names, contact information, account numbers, Social Security numbers and supporting documents are not published. Complaints appear after the company responds or after 15 days, whichever comes first.
