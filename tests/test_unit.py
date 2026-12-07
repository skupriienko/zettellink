"""Unit tests for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

from pathlib import Path

import pytest

from echo_inverse_luhmann_shoshin import (
    audit_luhmann_mirror,
    build_steelman_inverse,
    check_license_status,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)


def test_license_status() -> None:
    st = check_license_status()
    assert st.spdx_id == "Apache-2.0"
    assert st.osi_approved is True


def test_steelman_inverse_detects_absolutes_and_queries() -> None:
    rep = build_steelman_inverse("Microservices always improve team velocity")
    assert "always" in rep.detected_absolutes
    assert len(rep.disconfirming_queries) >= 4
    assert rep.inversion_strength >= 0.5


def test_luhmann_mirror_finds_isolated_sink_and_broken_links(tmp_path: Path) -> None:
    (tmp_path / "hub.md").write_text("See [[leaf]] and [[missing_note]].", encoding="utf-8")
    (tmp_path / "leaf.md").write_text("No outbound links here.", encoding="utf-8")
    (tmp_path / "orphan.md").write_text("Completely disconnected.", encoding="utf-8")

    rep = audit_luhmann_mirror(tmp_path)
    assert rep.total_notes == 3
    assert rep.isolated_notes == ["orphan.md"]
    assert rep.sink_notes == ["leaf.md"]
    assert len(rep.broken_links) == 1


def test_shoshin_detects_spike_without_priors() -> None:
    vals = [10.0, 10.2, 9.8, 10.1, 9.9, 10.0, 45.0]
    scan = scan_shoshin_anomalies(vals, z_threshold=3.5)
    assert len(scan.anomalies) == 1
    assert scan.anomalies[0].index == 6
    assert scan.anomalies[0].direction == "high"


def test_coupling_drift_detects_divergence_and_emits_script() -> None:
    sys_dist = {"a": 0.8, "b": 0.2}
    env_dist = {"a": 0.2, "b": 0.8}
    drift = monitor_coupling_drift(sys_dist, env_dist, drift_threshold=0.20)
    assert drift.drift_status == "DRIFT_ALERT"
    assert drift.l1_divergence > 0.5
    assert "set -euo pipefail" in drift.observer_script


def test_steelman_rejects_empty() -> None:
    with pytest.raises(ValueError):
        build_steelman_inverse("   ")


def test_shoshin_uniform_zero_mad_no_false_positives() -> None:
    scan = scan_shoshin_anomalies([3.0, 3.0, 3.0, 3.0])
    assert scan.mad == 0.0
    assert scan.anomalies == []


def test_luhmann_mirror_empty_vault(tmp_path: Path) -> None:
    rep = audit_luhmann_mirror(tmp_path)
    assert rep.total_notes == 0
    assert rep.blind_spot_ratio == 0.0
