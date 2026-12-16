"""Rate capacity retention utility with explicit zero-denominator guard."""


def compute_retention_pct(low_rate_mAh: float, high_rate_mAh: float) -> float:
    """Return high-rate discharge capacity retention (%) relative to low-rate reference."""
    if low_rate_mAh <= 0:
        raise ValueError("Reference low-rate capacity must be strictly positive (> 0 mAh).")
    return (high_rate_mAh / low_rate_mAh) * 100.0


def main() -> None:
    # Synthetic verification benchmark (expected: 75.00%)
    benchmark = compute_retention_pct(low_rate_mAh=2.0, high_rate_mAh=1.5)
    assert abs(benchmark - 75.0) < 1e-9, f"Unexpected benchmark result: {benchmark}"

    synthetic_samples = [(2.0, 1.5), (3.0, 2.5), (4.0, 3.0), (5.0, 4.5)]
    for low_q, high_q in synthetic_samples:
        ret = compute_retention_pct(low_rate_mAh=low_q, high_rate_mAh=high_q)
        print(f"Q_low={low_q:.2f} mAh, Q_high={high_q:.2f} mAh -> Retention: {ret:.2f}%")


if __name__ == "__main__":
    main()
