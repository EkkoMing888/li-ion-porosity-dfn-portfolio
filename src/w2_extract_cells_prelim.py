"""Preliminary extraction of calendered NMC622 half-cell metadata (Group4-Group6)."""

from pathlib import Path
import pandas as pd

# Fixed repository path skeleton
REPO_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = REPO_ROOT / "data" / "raw"
PROCESSED_DIR = REPO_ROOT / "data" / "processed"

CALENDERING_XLSX = RAW_DATA_DIR / "Intermediate measurements during calendering.xlsx"
PERFORMANCE_XLSX = RAW_DATA_DIR / "Half-cell (Cathode) Electrochemical Performance.xlsx"


def inspect_calendering_conditions(xlsx_path: Path) -> pd.DataFrame:
    """Filter mean calendering records (first 18 rows) for 120 degC, ~122.5 gsm NMC622 groups."""
    cond_df = pd.read_excel(
        xlsx_path,
        sheet_name="Cathode",
        header=1,
        usecols="A:F",
        nrows=18,
    )
    id_col = "Electrode ID (P-porous, M-medium, D-dense)"
    matched = cond_df[id_col].str.startswith("NEX_CAT_240_L_120_", na=False)
    return cond_df[matched].copy()


def extract_preliminary_cells(perf_xlsx: Path) -> pd.DataFrame:
    """Extract cell IDs, coating IDs, and measured porosities for replicate columns C-E."""
    col_letter_map = {2: "C", 3: "D", 4: "E"}
    group_condition_row = {4: 6, 5: 7, 6: 8}
    records = []

    for grp in [4, 5, 6]:
        sheet_name = f"Group{grp}"
        gi = pd.read_excel(
            perf_xlsx,
            sheet_name=sheet_name,
            header=None,
            nrows=24,
        )
        for col_idx in [2, 3, 4]:
            col_letter = col_letter_map[col_idx]
            records.append(
                {
                    "cell_id": gi.iloc[0, col_idx],
                    "coating_id": gi.iloc[7, col_idx],
                    "measured_porosity_pct": float(gi.iloc[23, col_idx]),
                    "group": sheet_name,
                    "condition_source": f"Cathode!B{group_condition_row[grp]}",
                    "porosity_source": f"{sheet_name}!{col_letter}24",
                }
            )

    return pd.DataFrame(records)


def main() -> None:
    if not CALENDERING_XLSX.is_file() or not PERFORMANCE_XLSX.is_file():
        raise FileNotFoundError(
            f"Raw Excel files not found in {RAW_DATA_DIR}. See data/raw/README.md."
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    selected_conditions = inspect_calendering_conditions(CALENDERING_XLSX)
    print("=== Matched Calendering Conditions ===")
    print(selected_conditions.to_string(index=False))

    cells_df = extract_preliminary_cells(PERFORMANCE_XLSX)
    out_csv = PROCESSED_DIR / "week2_cells_prelim.csv"
    cells_df.to_csv(out_csv, index=False)
    print(f"\nSaved {len(cells_df)} replicate cell records to: {out_csv}")


if __name__ == "__main__":
    main()
