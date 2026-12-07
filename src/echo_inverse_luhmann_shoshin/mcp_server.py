"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TextIO

from .engine import (
    audit_luhmann_mirror,
    build_steelman_inverse,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)
from .license_guard import check_license_status

MCP_PROTOCOL_VERSION = "2026-07-28"
SERVER_NAME = "echo-inverse-luhmann-shoshin-mcp"
SERVER_VERSION = "0.1.0"
MAX_PAYLOAD_BYTES = 4 * 1024 * 1024  # 4 MiB payload guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "build_steelman_inverse",
        "description": "Generate steelman counter-hypothesis and disconfirming queries.",
        "inputSchema": {
            "type": "object",
            "properties": {"claim": {"type": "string"}},
            "required": ["claim"],
        },
    },
    {
        "name": "audit_luhmann_mirror",
        "description": "Detect isolated notes, sinks, and broken links in a markdown vault.",
        "inputSchema": {
            "type": "object",
            "properties": {"vault_path": {"type": "string"}},
            "required": ["vault_path"],
        },
    },
    {
        "name": "scan_shoshin_anomalies",
        "description": "Run prior-free median/MAD anomaly detection on numeric observations.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "values": {"type": "array", "items": {"type": "number"}},
                "z_threshold": {"type": "number"},
            },
            "required": ["values"],
        },
    },
    {
        "name": "monitor_coupling_drift",
        "description": "Measure system-environment coupling drift and emit luhmann_observer.sh.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "system_dist": {"type": "object"},
                "env_dist": {"type": "object"},
                "drift_threshold": {"type": "number"},
            },
            "required": ["system_dist", "env_dist"],
        },
    },
    {
        "name": "check_license_status",
        "description": "Inspect OSS Apache-2.0 license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_response(data: dict[str, Any], is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "build_steelman_inverse":
        claim = arguments.get("claim")
        if not isinstance(claim, str):
            return _tool_text_response({"error": "'claim' string required"}, is_error=True)
        try:
            return _tool_text_response(build_steelman_inverse(claim).to_dict())
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "audit_luhmann_mirror":
        vault_path = arguments.get("vault_path")
        if not isinstance(vault_path, str):
            return _tool_text_response({"error": "'vault_path' string required"}, is_error=True)
        try:
            return _tool_text_response(audit_luhmann_mirror(Path(vault_path)).to_dict())
        except FileNotFoundError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "scan_shoshin_anomalies":
        raw_vals = arguments.get("values")
        if not isinstance(raw_vals, list):
            return _tool_text_response({"error": "'values' array required"}, is_error=True)
        z_threshold = float(arguments.get("z_threshold", 3.5))
        try:
            scan = scan_shoshin_anomalies([float(v) for v in raw_vals], z_threshold=z_threshold)
            return _tool_text_response(scan.to_dict())
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "monitor_coupling_drift":
        sys_raw = arguments.get("system_dist")
        env_raw = arguments.get("env_dist")
        if not isinstance(sys_raw, dict) or not isinstance(env_raw, dict):
            return _tool_text_response(
                {"error": "'system_dist' and 'env_dist' objects required"},
                is_error=True,
            )
        threshold = float(arguments.get("drift_threshold", 0.25))
        try:
            sys_dist = {str(k): float(v) for k, v in sys_raw.items()}
            env_dist = {str(k): float(v) for k, v in env_raw.items()}
            drift = monitor_coupling_drift(sys_dist, env_dist, drift_threshold=threshold)
            return _tool_text_response(drift.to_dict())
        except ValueError as exc:
            return _tool_text_response({"error": str(exc)}, is_error=True)

    if name == "check_license_status":
        return _tool_text_response(check_license_status().to_dict())

    raise KeyError(name)


def handle_raw_line(raw_line: str) -> dict[str, Any] | None:
    """Process a single JSON-RPC 2.0 request line with a 4 MiB payload guard."""
    encoded_len = len(raw_line.encode("utf-8"))
    if encoded_len > MAX_PAYLOAD_BYTES:
        return _jsonrpc_error(
            None,
            -32600,
            f"Payload exceeds 4 MiB limit ({encoded_len} bytes > {MAX_PAYLOAD_BYTES})",
        )
    try:
        req = json.loads(raw_line)
    except json.JSONDecodeError as exc:
        return _jsonrpc_error(None, -32700, f"Parse error: {exc}")

    if not isinstance(req, dict) or req.get("jsonrpc") != "2.0":
        return _jsonrpc_error(None, -32600, "Invalid JSON-RPC 2.0 request")

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(method, str):
        return _jsonrpc_error(req_id, -32600, "Missing method name")

    if req_id is None and method.startswith("notifications/"):
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": MCP_PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "params must be an object")
        tool_name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(tool_name, str) or not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid tool name or arguments")
        try:
            res = _dispatch_tool(tool_name, arguments)
            return _jsonrpc_result(req_id, res)
        except KeyError:
            return _jsonrpc_error(req_id, -32602, f"Unknown tool: {tool_name}")

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop."""
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        stripped = line.strip()
        if not stripped:
            continue
        response = handle_raw_line(stripped)
        if response is not None:
            out_stream.write(json.dumps(response, separators=(",", ":")) + "\n")
            out_stream.flush()
    return 0


def main() -> int:
    """MCP server entrypoint."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
