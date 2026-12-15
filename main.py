"""One spreadsheet formula that saves an hour.

Latest status per customer from a stacked CRM export, in a single
Sheets spill: SORT newest-first, FILTER drops blanks, SORTN mode 2
keeps the first (newest) row per customer.
"""

from pathlib import Path

ENTRY = """LATEST STATUS PER CUSTOMER, DUPLICATES GONE — Google Sheets, 1 spill formula.
Paste in E2 (customer in A2:A, status in B2:B, date in C2:C):
=SORTN(SORT(FILTER(A2:C,A2:A<>""),3,FALSE),9^9,2,1,TRUE)
Example — Ana|Open|2026-12-01, Ben|Open|2026-12-03, Ana|Closed|2026-12-10, Ben|Waiting|2026-12-05
Result spills from E2: Ana|Closed|2026-12-10 / Ben|Waiting|2026-12-05
When: a CRM export stacks every status change as its own row and you need one current row per customer.
Check: SORT puts newest first, SORTN mode 2 keeps the first row per customer in column A — if dates are text, sorting is alphabetical and the 'latest' row is wrong, so format C as dates; blank rows are dropped by FILTER, so the open range is safe; on a tied date the row higher in the sheet wins, so keep the newest entry on top; keep E2's spill area empty or #REF!."""

TARGET = Path("/output/entry.txt")


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    publish()
