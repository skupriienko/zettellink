# echo-inverse-luhmann-shoshin

Zero-dependency Python CLI and MCP (`2026-07-28`) server unifying four Luhmann systems-theory & anti-echo-chamber BWI tools under Apache-2.0:

1. **Echo Chamber Inverse (`#268`)**: Steelman counter-hypothesis & disconfirming query builder.
2. **Luhmann's Mirror (`#209`)**: Second-order observation blind-spot & isolated-note detector across Zettelkasten/OKF markdown vaults.
3. **Shoshin Anomaly Scanner (`#211`)**: Prior-free distribution anomaly scanner using robust median/MAD and Shannon entropy.
4. **Luhmann Observer (`#217`)**: System-environment coupling drift monitor & `luhmann_observer.sh` emitter.

## Quick Start

```bash
PYTHONPATH=src python -m echo_inverse_luhmann_shoshin.cli steelman "Microservices always improve velocity"
PYTHONPATH=src python -m echo_inverse_luhmann_shoshin.cli mirror ./vault
PYTHONPATH=src python -m echo_inverse_luhmann_shoshin.cli shoshin samples.json
PYTHONPATH=src python -m echo_inverse_luhmann_shoshin.cli observer coupling.json --emit-script
PYTHONPATH=src python -m echo_inverse_luhmann_shoshin.mcp_server
```

## License

Apache-2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE).
