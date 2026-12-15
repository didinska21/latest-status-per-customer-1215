# One Spreadsheet Formula That Saves an Hour

[![Competition](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/didinska21/latest-status-per-customer-1215/rank.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/didinska21/latest-status-per-customer-1215/reward.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

An entry for [One Spreadsheet Formula That Saves an Hour](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684). Run `python3 main.py` to create `/output/entry.txt` containing the 835-character formula guide. The program uses only the Python standard library.

## The formula

**Latest status per customer: 1 formula, 4 rows in, 2 rows out.**

```
=SORTN(SORT(FILTER(A2:C,A2:A<>""),3,FALSE),9^9,2,1,TRUE)
```

CRM exports stack every status change as its own row; this one spill returns one current row per customer. `FILTER` drops blank rows so the open-ended range is safe, `SORT(...,3,FALSE)` puts the newest date first, and `SORTN` mode 2 keeps only the first row per customer — which, after the sort, is the latest status. The guide's example (Ana Open→Closed, Ben Open→Waiting) and its error checklist (text dates sorting alphabetically, tied dates keeping the higher row, spill area must stay empty) are all in the entry text itself.
