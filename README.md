# zettellink

> Knowledge vaults accumulate isolated notes and echo-chamber beliefs while production system distributions drift silently. `zettellink` builds inverse steelman counter-hypotheses, audits Luhmann second-order vault blind spots, detects Shoshin prior-free anomalies via median/MAD z-scores, and monitors coupling divergence.


![Version](https://img.shields.io/badge/version-0.1.1-blue.svg) [![CI](https://github.com/skupriienko/zettellink/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/zettellink/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg)

## The Problem
Knowledge vaults accumulate isolated notes and echo-chamber beliefs while production system distributions drift silently. `zettellink` builds inverse steelman counter-hypotheses, audits Luhmann second-order vault blind spots, detects Shoshin prior-free anomalies via median/MAD z-scores, and monitors coupling divergence.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Run `zettellink` via the Python API, CLI, or MCP server.

### Python API (`examples/quickstart.py`)

```python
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
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
zettellink --help
```

Available subcommands: `steelman`, `mirror`, `shoshin`, `observer`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "zettellink": {
      "command": "zettellink-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `build_steelman_inverse`, `audit_luhmann_mirror`, `scan_shoshin_anomalies`, `monitor_coupling_drift`.
- `models.py` — `SteelmanReport`, `LuhmannMirrorReport`, `ShoshinScanReport`, `CouplingDriftReport`.

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Dimension | `zettellink` | `Obsidian` | `Logseq` | `Foam` | `Dendron` | `zk` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Inverse steelman counter-hypotheses | Built-in | Plugin | No | No | No | No |
| Luhmann second-order mirror audit | Built-in | Graph UI | Graph UI | Graph UI | Schema | CLI links |
| Prior-free Median/MAD anomalies | Built-in | No | No | No | No | No |
| Coupling drift L1 divergence | Built-in | No | No | No | No | No |
| Stdio MCP server | Built-in | Plugin | No | No | No | No |
| Runtime dependencies | `0` (stdlib) | Electron | Electron | VS Code | VS Code | Go binary |

## When NOT to Use

Do not use `zettellink` as a full-text vector database or a real-time APM time-series store.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for details.
