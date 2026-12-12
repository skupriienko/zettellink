"""zettellink public API."""

from __future__ import annotations

from .engine import (
    audit_luhmann_mirror,
    build_steelman_inverse,
    monitor_coupling_drift,
    scan_shoshin_anomalies,
)
from .license_guard import LicenseStatus, check_license_status
from .models import (
    CouplingDriftReport,
    LuhmannMirrorReport,
    ShoshinAnomaly,
    ShoshinScanReport,
    SteelmanReport,
)

__all__ = [
    "CouplingDriftReport",
    "LicenseStatus",
    "LuhmannMirrorReport",
    "ShoshinAnomaly",
    "ShoshinScanReport",
    "SteelmanReport",
    "audit_luhmann_mirror",
    "build_steelman_inverse",
    "check_license_status",
    "monitor_coupling_drift",
    "scan_shoshin_anomalies",
]

__version__ = "0.1.2"
