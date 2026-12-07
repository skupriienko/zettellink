"""CLI entrypoint for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import (
    audit_luhmann_mirror,
    build_steelman_inverse,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for echo-inverse-luhmann-shoshin CLI."""
    parser = argparse.ArgumentParser(
        prog="echo-inverse-luhmann-shoshin",
        description=(
            "Echo Chamber Inverse steelman builder, Luhmann 2nd-order blind-spot mirror, "
            "Shoshin prior-free anomaly scanner, and coupling drift monitor."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_steel = sub.add_parser("steelman", help="Generate steelman counter-hypothesis.")
    p_steel.add_argument("claim", help="Claim or hypothesis text.")

    p_mirror = sub.add_parser("mirror", help="Audit markdown vault for blind spots.")
    p_mirror.add_argument("vault_path", help="Path to markdown/Zettelkasten vault.")

    p_shoshin = sub.add_parser("shoshin", help="Scan JSON numeric array for anomalies.")
    p_shoshin.add_argument("samples_json", help="Path to JSON array of numbers.")
    p_shoshin.add_argument("--z-threshold", type=float, default=3.5)

    p_obs = sub.add_parser("observer", help="Monitor system-environment coupling drift.")
    p_obs.add_argument("coupling_json", help="JSON with 'system' and 'environment' maps.")
    p_obs.add_argument("--threshold", type=float, default=0.25)
    p_obs.add_argument("--emit-script", action="store_true")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run CLI command and return process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "steelman":
        rep = build_steelman_inverse(args.claim)
        print(json.dumps(rep.to_dict(), indent=2))
        return 0

    if args.command == "mirror":
        mirror = audit_luhmann_mirror(Path(args.vault_path))
        print(json.dumps(mirror.to_dict(), indent=2))
        return 0

    if args.command == "shoshin":
        raw = json.loads(Path(args.samples_json).read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            raise ValueError("samples_json must contain a JSON array of numbers")
        vals = [float(x) for x in raw]
        scan = scan_shoshin_anomalies(vals, z_threshold=args.z_threshold)
        print(json.dumps(scan.to_dict(), indent=2))
        return 0 if not scan.anomalies else 1

    if args.command == "observer":
        raw = json.loads(Path(args.coupling_json).read_text(encoding="utf-8"))
        if not isinstance(raw, dict):
            raise ValueError("coupling_json must be a JSON object")
        sys_dist = {str(k): float(v) for k, v in raw.get("system", {}).items()}
        env_dist = {str(k): float(v) for k, v in raw.get("environment", {}).items()}
        drift = monitor_coupling_drift(sys_dist, env_dist, drift_threshold=args.threshold)
        if args.emit_script:
            print(drift.observer_script, end="")
        else:
            print(json.dumps(drift.to_dict(), indent=2))
        return 0 if drift.drift_status == "COUPLED" else 1

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
