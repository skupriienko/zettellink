"""Property, mutation, and fuzz tests for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

import random

from echo_inverse_luhmann_shoshin import (
    build_steelman_inverse,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)


def test_property_divergences_bounded_in_unit_interval() -> None:
    rng = random.Random(7)
    for _ in range(25):
        keys = ["k1", "k2", "k3", "k4"]
        sys_d = {k: rng.uniform(0.0, 10.0) for k in keys}
        env_d = {k: rng.uniform(0.0, 10.0) for k in keys}
        rep = monitor_coupling_drift(sys_d, env_d)
        assert 0.0 <= rep.l1_divergence <= 1.0 + 1e-9
        assert 0.0 <= rep.js_divergence <= 1.0 + 1e-9


def test_property_identical_distributions_zero_divergence() -> None:
    dist = {"api": 0.5, "db": 0.3, "cache": 0.2}
    rep = monitor_coupling_drift(dist, dist)
    assert rep.l1_divergence == 0.0
    assert rep.js_divergence == 0.0
    assert rep.drift_status == "COUPLED"


def test_mutation_adding_outlier_triggers_shoshin_anomaly() -> None:
    base = [5.0, 5.1, 4.9, 5.2, 4.8, 5.0]
    assert scan_shoshin_anomalies(base).anomalies == []
    mutated = base + [50.0]
    assert len(scan_shoshin_anomalies(mutated).anomalies) == 1


def test_mutation_adding_absolute_increases_inversion_strength() -> None:
    soft = build_steelman_inverse("Caching improves read throughput")
    absolute = build_steelman_inverse("Caching always guarantees zero latency")
    assert absolute.inversion_strength > soft.inversion_strength


def test_fuzz_steelman_and_shoshin_never_crash() -> None:
    rng = random.Random(2026)
    for _ in range(25):
        text = "".join(rng.choices("abc xyz always never 123 ", k=rng.randint(1, 20))) + "x"
        rep = build_steelman_inverse(text)
        assert 0.0 <= rep.inversion_strength <= 1.0
        nums = [rng.uniform(-100.0, 100.0) for _ in range(rng.randint(3, 15))]
        scan = scan_shoshin_anomalies(nums)
        assert scan.shannon_entropy >= 0.0
