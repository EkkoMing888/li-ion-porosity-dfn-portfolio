# Engineering & Data Verification Log (*Plausibilitätsprüfung*)

This log documents key data-cleaning decisions, coordinate-lineage audits, and physical boundary checks conducted throughout the project.

---

## [2026-11-30] Entry 01 — Rate Retention Metric & Zero-Denominator Guard
- **Artifact:** `src/w1_rate_retention.py`
- **Verification & Design Decision:**
  - Defined high-rate discharge retention strictly on a per-cell basis ($100 \times Q_{\text{high}} / Q_{\text{low}}$) rather than dividing group-averaged capacities, preserving cell-to-cell variance for small replicate counts ($n = 3$).
  - Added explicit `ValueError` guard for non-positive reference capacity ($Q_{\text{low}} \le 0$) to prevent silent `inf`/`NaN` propagation into downstream summary statistics.
- **Physical Scope Note:** Distinguished two coupled Li transport scales in porous electrodes: liquid-phase $\text{Li}^+$ migration/diffusion across tortuous electrolyte pores ($D_{\text{eff}}$) vs. solid-state radial diffusion inside active material particles ($D_s$).

---

## [2026-12-13] Entry 02 — Warwick Calendering Dataset Structure & Pitfall Audit
- **Artifacts:** `src/w2_extract_cells_prelim.py`, `data/processed/week2_cells_prelim.csv`
- **Data Quality Findings & Mitigations:**
  1. **Nominal vs. Calculated Coating Weight:** While experimental group labels refer to a nominal $120\text{ g/m}^2$ loading (`L` series) at $120\text{ }^\circ\text{C}$ roll temperature, the `Cathode` condition table reports a calculated target coating weight of $122.48\text{ g/m}^2$ and target porosities of $39.44\% / 33.83\% / 28.22\%$ (nominal $40\% / 35\% / 30\%$). Filtering is therefore anchored on primary key prefix `NEX_CAT_240_L_120_[P/M/D]` (`Cathode` rows 6–8) rather than approximate numeric matching.
  2. **Duplicate ID Block in Raw Condition Sheet:** Rows 22+ of `Cathode` repeat identical Electrode IDs to report standard deviations rather than mean conditions. Restricted `pd.read_excel(..., nrows=18)` to prevent duplicate row joins.
  3. **Replicate vs. Summary Columns:** In `Half-cell (Cathode) Electrochemical Performance.xlsx` (`Group4`–`Group6`), only columns `C:E` represent individual coin cells (`DD013`–`DD040`), whereas `F:G` store pre-aggregated mean and standard deviation. Restricted extraction to `C:E` (`col_idx in [2, 3, 4]`) with dynamic Excel coordinate tracking (`GroupX!Col24`).
