# zettellink Technical Specification

**Package:** `zettellink` (`zettellink`) · **Version:** `0.1.1`

## Problem Statement

Knowledge vaults accumulate orphan notes and echo-chamber assumptions while production distributions drift silently.

## Architecture & Modules

- `engine.py` — `build_steelman_inverse`, `audit_luhmann_mirror`, `scan_shoshin_anomalies`, `monitor_coupling_drift`.
- `models.py` — `SteelmanReport`, `LuhmannMirrorReport`, `ShoshinScanReport`, `CouplingDriftReport`.

## Invariants & Verification

- Shoshin anomaly scanner uses robust median/MAD modified z-scores without prior distribution assumptions.
- Coupling drift computes both L1 and Jensen-Shannon divergence.
