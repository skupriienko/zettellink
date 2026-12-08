"""Quickstart example for zettellink."""
from pathlib import Path
import tempfile
from zettellink import (
    audit_luhmann_mirror,
    build_steelman_inverse,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)


def main() -> None:
    steel = build_steelman_inverse("Strict type checking always slows down prototyping.")
    assert steel.steelman_counter_hypothesis

    shoshin = scan_shoshin_anomalies([10.0, 10.2, 9.9, 10.1, 42.0], z_threshold=3.5)
    assert len(shoshin.anomalies) >= 1

    drift = monitor_coupling_drift({"api": 0.7, "batch": 0.3}, {"api": 0.3, "batch": 0.7})
    assert drift.l1_divergence > 0.0

    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp)
        (p / "a.md").write_text("# A\nLinks to [[b]].\n", encoding="utf-8")
        (p / "b.md").write_text("# B\nLeaf note.\n", encoding="utf-8")
        mirror = audit_luhmann_mirror(p)
        assert mirror.total_notes == 2
    print("zettellink quickstart passed:", len(shoshin.anomalies), drift.drift_status)


if __name__ == "__main__":
    main()
