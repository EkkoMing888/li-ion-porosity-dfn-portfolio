# Porosity, Tortuosity & Rate Capability in Calendered Li-Ion Electrodes
### Pilot-Scale Experimental Data Analysis & PyBaMM Doyle–Fuller–Newman (DFN) Modeling

> **Author:** Zezhang Ming (M.Sc. Mechanical Engineering / *Maschinenwesen*, Technical University of Munich)  
> **Status:** Active Engineering Portfolio (`WiSe 2026/27`)

---

## 1. Motivation & Research Question
High volumetric energy density in lithium-ion cells requires dense, thick electrode coatings achieved via calendering. However, reducing porosity ($\varepsilon$) and extending coating thickness ($L$) increase ionic path tortuosity ($\tau$), creating electrolyte $\text{Li}^+$ depletion bottlenecks under fast-charging or high-rate discharge.

**Core Question:**
1. *Experimental (Cathode Half-Cells):* At fixed calendering roll temperature ($120\text{ }^\circ\text{C}$) and target areal loading ($\approx 122.5\text{ g/m}^2$), how does target porosity ($40\% \to 35\% \to 30\%$) affect low-rate volumetric capacity ($0.2\text{C}$) versus high-rate capacity retention ($5\text{C}/0.2\text{C}$)?
2. *Physics-Based Modeling (PyBaMM DFN):* Under isothermal Doyle–Fuller–Newman (DFN) full-cell conditions, how do C-rate ($0.1\text{C}$–$2\text{C}$) and electrolyte Bruggeman tortuosity exponent ($b = 1.5 \text{ vs. } 2.0$ at fixed $\varepsilon$) govern internal electrolyte concentration gradients ($\Delta c_e$) and voltage cut-off behavior?

---

## 2. Repository Structure

```text
li-ion-porosity-dfn-portfolio/
├── data/
│   ├── raw/                 # Place Warwick raw .xlsx tables here (excluded from Git; see data/raw/README.md)
│   └── processed/           # Cleaned, cell-coordinate-traceable CSV tables
├── src/                     # Modular analysis & simulation scripts
├── results/
│   └── figures/             # 300 DPI publication-style figures
├── docs/
│   └── Engineering_Log.md   # Data quality checks, lineage verification & modeling assumptions
└── requirements.txt         # Python dependencies
```

---

## 3. Current Progress & Roadmap
- [x] **Module 1 — Core Metrics & Validation Guards** (`src/w1_rate_retention.py`): Rate-retention calculation utility with zero-denominator input guards.
- [x] **Module 2 — Calendering Condition Filtering & Cell Mapping** (`src/w2_extract_cells_prelim.py`): Automated filtering of `NEX_CAT_240_L_120_[P/M/D]` conditions ($n = 9$ replicate half-cells across `Group4`–`Group6`).
- [ ] **Module 3 — Complete Coordinate-Traceable Table & Porosity Trade-Off Figure**: Full $0.2\text{C}/5\text{C}$ capacity lineage verification (`DD013` manual benchmark) and dual-panel scatter/mean plot.
- [ ] **Module 4 — Isothermal PyBaMM DFN Multi-Rate Simulation**: Electrolyte $\text{Li}^+$ depletion profiling across electrode thickness at iso-capacity.
- [ ] **Module 5 — Fixed-Porosity Bruggeman Sensitivity & Technical Brief**: Single-parameter tortuosity sensitivity ($b = 1.5 \to 2.0$) and experimental EIS validation design for structured graphite anodes.

---

## 4. Quick Reproduction

```bash
pip install -r requirements.txt
python src/w1_rate_retention.py
python src/w2_extract_cells_prelim.py
```

See [`docs/Engineering_Log.md`](docs/Engineering_Log.md) for detailed data-cleaning verification notes and physical boundary conditions.
