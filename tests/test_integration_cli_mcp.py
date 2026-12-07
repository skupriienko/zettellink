"""Integration tests for CLI and MCP 2026-07-28 server."""

from __future__ import annotations

import json
from pathlib import Path

from echo_inverse_luhmann_shoshin.cli import main as cli_main
from echo_inverse_luhmann_shoshin.mcp_server import (
    MAX_PAYLOAD_BYTES,
    MCP_PROTOCOL_VERSION,
    handle_raw_line,
)


def test_cli_subcommands(tmp_path: Path) -> None:
    assert cli_main(["steelman", "Static typing always prevents bugs"]) == 0

    vault = tmp_path / "vault"
    vault.mkdir()
    (vault / "a.md").write_text("[[b]]", encoding="utf-8")
    (vault / "b.md").write_text("[[a]]", encoding="utf-8")
    assert cli_main(["mirror", str(vault)]) == 0

    samples = tmp_path / "samples.json"
    samples.write_text(json.dumps([1.0, 1.1, 0.9, 1.0]), encoding="utf-8")
    assert cli_main(["shoshin", str(samples)]) == 0

    coupling = tmp_path / "coupling.json"
    coupling.write_text(
        json.dumps({"system": {"a": 1.0}, "environment": {"a": 1.0}}),
        encoding="utf-8",
    )
    assert cli_main(["observer", str(coupling), "--emit-script"]) == 0


def test_mcp_initialize_and_tools_list() -> None:
    init_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    )
    assert init_resp is not None
    assert init_resp["result"]["protocolVersion"] == MCP_PROTOCOL_VERSION

    list_resp = handle_raw_line(
        json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    )
    assert list_resp is not None
    names = {t["name"] for t in list_resp["result"]["tools"]}
    assert {
        "build_steelman_inverse",
        "audit_luhmann_mirror",
        "scan_shoshin_anomalies",
        "monitor_coupling_drift",
        "check_license_status",
    }.issubset(names)


def test_mcp_tools_call_and_4mib_guard() -> None:
    call_resp = handle_raw_line(
        json.dumps(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {
                    "name": "scan_shoshin_anomalies",
                    "arguments": {"values": [10, 10, 10, 10, 100]},
                },
            }
        )
    )
    assert call_resp is not None
    assert call_resp["result"]["isError"] is False
    payload = json.loads(call_resp["result"]["content"][0]["text"])
    assert len(payload["anomalies"]) == 1

    err_resp = handle_raw_line("x" * (MAX_PAYLOAD_BYTES + 64))
    assert err_resp is not None
    assert err_resp["error"]["code"] == -32600
