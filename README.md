# echo-inverse-luhmann-shoshin

[![CI](https://github.com/skupriienko/echo-inverse-luhmann-shoshin/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/echo-inverse-luhmann-shoshin/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Echo-chamber inverse steelman builder, Luhmann second-order blind-spot mirror, Shoshin prior-free anomaly scanner, and system-environment coupling drift monitor.

## Why It Exists

Teams and autonomous agents converge on self-reinforcing echo chambers that hide structural blind spots. `echo-inverse-luhmann-shoshin` operationalizes second-order systems theory to surface what your current frame cannot observe.

## First-Principles Architecture

- **Inverse Steelman Builder (`engine.py`)**: Constructs the strongest possible counter-position (`build_steelman_inverse`) against a consensus thesis (`SteelmanReport`).
- **Luhmann 2nd-Order Blind-Spot Mirror**: Audits observer-frame distinctions (`audit_luhmann_mirror`) to identify unexamined binary assumptions (`LuhmannMirrorReport`).
- **Shoshin Prior-Free Anomaly Scanner**: Detects weak signals and anomalies (`scan_shoshin_anomalies`) without prior-belief suppression.
- **Coupling Drift Monitor**: Tracks divergence between internal system models and external environment feedback (`monitor_coupling_drift`).

## Installation

```bash
pip install "git+https://github.com/skupriienko/echo-inverse-luhmann-shoshin.git"
```

## CLI Quickstart

Available subcommands: `mirror`, `observer`, `shoshin`, `steelman`

```bash
echo-inverse-luhmann-shoshin --help
echo-inverse-luhmann-shoshin steelman --help
```

## Python API Quickstart

```python
from echo_inverse_luhmann_shoshin import build_steelman_inverse, audit_luhmann_mirror

report = build_steelman_inverse("All internal tools should be rewritten in-house.")
print(report)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `echo-inverse-luhmann-shoshin-mcp`.

Available MCP tools: `build_steelman_inverse`, `audit_luhmann_mirror`, `scan_shoshin_anomalies`, `monitor_coupling_drift`, `check_license_status`

```json
{
  "mcpServers": {
    "echo-inverse-luhmann-shoshin": {
      "command": "echo-inverse-luhmann-shoshin-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under the **Apache-2.0** License. See [LICENSE](LICENSE) for full details.
