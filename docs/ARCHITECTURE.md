# Architecture: zettellink

This document specifies the internal architecture, inverse steelman generator, Luhmann second-order vault blind-spot auditor, Shoshin prior-free median/MAD anomaly scanner, coupling drift L1 divergence monitor, CLI/MCP interfaces, and AIAG-VDA FMEA for `zettellink` (`v0.1.2`).

---

## 1. Architectural Overview

`zettellink` is a **zero-runtime-dependency Python (`>=3.11`) knowledge-vault and epistemic drift auditor** (`dependencies = []` in `pyproject.toml`). It inspects local Markdown Zettelkasten vaults and numeric metric distributions offline—surfacing isolated notes, echo-chamber claims, prior-free anomalies, and coupling divergence without Electron apps, vector databases, or external telemetry APIs.

---

## 2. End-to-End Epistemic & Vault Audit Pipeline

```text
  +----------------------------+     +----------------------------+
  | Claims / *.md Vault /      | --> | cli.py (zettellink) /      |
  | Series / Distribution Pair |     | mcp_server.py (Stdio MCP)  |
  +----------------------------+     +----------------------------+
                                                  |
          +-------------------+-------------------+-------------------+
          v                   v                   v                   v
  +---------------+   +---------------+   +---------------+   +---------------+
  | build_steelman|   | audit_luhmann |   | scan_shoshin_ |   | monitor_      |
  | _inverse()    |   | _mirror()     |   | anomalies()   |   | coupling_drift|
  | Counter-      |   | Vault blind-  |   | Median / MAD  |   | L1 divergence |
  | hypothesis    |   | spot & links  |   | z-score scan  |   | monitor       |
  +-------+-------+   +-------+-------+   +-------+-------+   +-------+-------+
          |                   |                   |                   |
          +-------------------+-------------------+-------------------+
                                                  |
                                                  v
                                     +----------------------------+
                                     | models.py + license_guard  |
                                     | Typed Dataclass Reports    |
                                     | Deterministic JSON Verdict |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities (`src/zettellink/`)

| Module | Key Symbols / Responsibility |
| :--- | :--- |
| `src/zettellink/engine.py` | Implements `build_steelman_inverse()`, `audit_luhmann_mirror()`, `scan_shoshin_anomalies()`, and `monitor_coupling_drift()`. |
| `src/zettellink/models.py` | Typed dataclasses: `SteelmanReport`, `LuhmannMirrorReport`, `ShoshinScanReport`, and `CouplingDriftReport`. |
| `src/zettellink/cli.py` | `zettellink` CLI entrypoint supporting `steelman`, `mirror`, `shoshin`, and `observer`. |
| `src/zettellink/mcp_server.py` | `zettellink-mcp` Stdio JSON-RPC 2.0 server exposing all four analytical tools. |
| `src/zettellink/license_guard.py` | License verification helper (`Apache-2.0`). |

---

## 4. Analytical Capabilities & Invariants

1. **Inverse Steelman (`build_steelman_inverse`):** Constructs a structured counter-hypothesis to challenge absolute claims (e.g., `"always"` statements) and prevent confirmation bias.
2. **Luhmann Second-Order Mirror (`audit_luhmann_mirror`):** Parses `[[wikilink]]` topology across Markdown vaults to report `total_notes`, isolated leaf/orphan notes, and structural blind spots.
3. **Shoshin Prior-Free Anomaly Scan (`scan_shoshin_anomalies`):** Uses robust **median / MAD (Median Absolute Deviation)** z-scores (`z_threshold=3.5`) so extreme outliers do not mask themselves by inflating the sample mean and standard deviation.
4. **Coupling Drift Monitor (`monitor_coupling_drift`):** Computes exact L1 divergence between baseline and current subsystem distributions to surface silent architectural drift.

---

## 5. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mean/SD masking outliers | Missed anomaly spike | Classical z-score sensitivity | High | Median/MAD robust z-score (`engine.py`) | Anomaly unit tests |
| Echo-chamber vault rot | Unchallenged beliefs | Isolated `[[wikilink]]` notes | Medium | `audit_luhmann_mirror()` | Temp-vault fixture test |
| Confirmation bias | Flawed technical bet | Unchecked absolute claim | Medium | `build_steelman_inverse()` | Steelman unit test |
| Silent coupling drift | Unexpected load shift | Unmonitored distribution change | High | `monitor_coupling_drift()` (L1) | Divergence unit test |
| Zero-MAD flat series | Division by zero | Constant input array | Medium | Guarded MAD denominator | Edge-case test |
| Invalid vault directory | Unhandled CLI crash | Missing path | Low | Explicit path validation | CLI error test |

---

## 6. Exit Codes & Integration

| Exit Code | Meaning | Action |
| :--- | :--- | :--- |
| `0` | Audit completed cleanly | Consume JSON report |
| `1` | Vault read error or analysis failure | Inspect diagnostics JSON |
| `2` | Invalid CLI subcommand or flag | Run `zettellink --help` |

---

## 7. Related Documentation

- [README](../README.md) — overview, quickstart, CLI/MCP, and competitive matrix
- [Specification](spec.md) — formal specification
- [Quickstart Example](../examples/quickstart.py) — runnable end-to-end script
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs Obsidian, Logseq, Foam, Dendron, and `zk`

## 8. Operational Constraints

- Zero runtime Python dependencies (`dependencies = []`, Python `>=3.11`).
- Offline deterministic analysis: not a full-text vector database or real-time APM time-series store.
- Strict `mypy` typing (`strict = true`) and `ruff` linting configured in `pyproject.toml`.
- Licensed under **Apache-2.0** (`LICENSE`).

## 9. Verification Summary

- Run `pytest -q` and `mypy src/zettellink` to verify all four modules and strict typing.
- Run `python examples/quickstart.py` to exercise steelman, shoshin, drift, and Luhmann mirror end to end.

## 10. Supported Interfaces

- Python SDK: `build_steelman_inverse`, `audit_luhmann_mirror`, `scan_shoshin_anomalies`, `monitor_coupling_drift`.
- CLI: `zettellink steelman | mirror | shoshin | observer`.
- MCP: `zettellink-mcp` over Stdio JSON-RPC 2.0.
- All four epistemic and vault checks execute offline with zero outbound network calls.
- Refer to `docs/spec.md` for full threshold defaults and schema fields.
