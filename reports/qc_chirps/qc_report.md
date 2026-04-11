# CHIRPS QC summary
- Input          : `data\raw\chirps\chirps_1993_2024_p25_et.nc`
- Time range     : 1993-01-01 -- 2024-12-31
- Missing days   : 0
- Duplicate steps: 0
- Negative cells (count): 0
- Extreme cells > 300 mm/day: 0
- Fill-value sentinels found: 0
- Max NaN fraction (any pixel): 100.0%
- Longest dry run (domain mean): 31 days
- Figures: `reports\qc_chirps\figures`

## Checks passed
- [x] Fill-value scan (A)
- [x] Monotonic time & uniform grid step (E, F)
- [x] Temporal QA -- duplicates & missing days
- [x] Coordinate bounds (G)
- [x] Value QA -- negatives & extremes
- [x] NaN fraction map (B)
- [x] Per-year annual total (C)
- [x] Cross-year continuity (I)
- [x] Rainfall distribution histogram (D)
- [x] Consecutive dry-day runs (H)

## Recommendation
- Review figures; if OK, proceed to grid/mask notebook.