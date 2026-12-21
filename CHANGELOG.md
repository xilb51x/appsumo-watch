# Changelog (appsumo-data)

## 2026-12-17 9:15 PM ET - CTO-125: Fox Signals row, purchase_date and refund_by in capabilities.csv

- **What changed:** `appsumo/capabilities.csv` 138 -> 139 rows. Added the Fox Signals row (vendor site https://www.getfoxsignals.com returned HTTP 200 on Dec 17 2026; redeemed, purchased 2024-11-22; mobile app only). Added two columns at the end: `purchase_date` (ISO dates, ";" between several purchases; from the audit tracker and `appsumo/products.csv`, the saved AppSumo products export) and `refund_by` (the tracker's recorded refund-by date for 10 tools; otherwise latest purchase date + 60 days, the AppSumo standard window). All 139 rows have both. Existing columns and rows unchanged.
- **Why:** GROK CTO TASK v1.3 items 4 and 5. The live AppSumo products page redirects to login, so no signed-in check was done.
- **NCB:** `ncb_sync.py` on main reads only its allowlisted columns and writes purchase_date/refund_by as null on insert, but never overwrites those two columns on update. Fox Signals will be inserted by the next daily sync after merge; the date columns reach NCB only after ncb_sync.py is changed to read them (not done here).
- **Verified:** existing 29 columns byte-identical per row; `build_owned()` reads 139 rows including Fox Signals; gitleaks 0.
- **How to undo:** revert this PR.

