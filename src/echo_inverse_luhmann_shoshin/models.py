"""Typed data models for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class SteelmanReport:
    """Steelman counter-hypothesis and disconfirming query bundle (#268)."""

    original_claim: str
    detected_absolutes: list[str]
    implicit_assumptions: list[str]
    steelman_counter_hypothesis: str
    disconfirming_queries: list[str]
    inversion_strength: float

    def to_dict(self) -> dict[str, Any]:
        """Serialize steelman report to dictionary."""
        return {
            "original_claim": self.original_claim,
            "detected_absolutes": list(self.detected_absolutes),
            "implicit_assumptions": list(self.implicit_assumptions),
            "steelman_counter_hypothesis": self.steelman_counter_hypothesis,
            "disconfirming_queries": list(self.disconfirming_queries),
            "inversion_strength": round(self.inversion_strength, 4),
        }


@dataclass(frozen=True)
class LuhmannMirrorReport:
    """Second-order observation blind-spot report for a markdown vault (#209)."""

    vault_path: str
    total_notes: int
    total_edges: int
    isolated_notes: list[str]
    sink_notes: list[str]
    broken_links: list[str]
    blind_spot_ratio: float
    recommendations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize Luhmann mirror report to dictionary."""
        return {
            "vault_path": self.vault_path,
            "total_notes": self.total_notes,
            "total_edges": self.total_edges,
            "isolated_notes": list(self.isolated_notes),
            "sink_notes": list(self.sink_notes),
            "broken_links": list(self.broken_links),
            "blind_spot_ratio": round(self.blind_spot_ratio, 4),
            "recommendations": list(self.recommendations),
        }


@dataclass(frozen=True)
class ShoshinAnomaly:
    """Single prior-free anomaly observation."""

    index: int
    value: float
    modified_z: float
    direction: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize anomaly point to dictionary."""
        return {
            "index": self.index,
            "value": round(self.value, 6),
            "modified_z": round(self.modified_z, 4),
            "direction": self.direction,
        }


@dataclass(frozen=True)
class ShoshinScanReport:
    """Prior-free distribution anomaly scan report (#211)."""

    sample_count: int
    median: float
    mad: float
    shannon_entropy: float
    z_threshold: float
    anomalies: list[ShoshinAnomaly]

    def to_dict(self) -> dict[str, Any]:
        """Serialize Shoshin scan report to dictionary."""
        return {
            "sample_count": self.sample_count,
            "median": round(self.median, 6),
            "mad": round(self.mad, 6),
            "shannon_entropy": round(self.shannon_entropy, 4),
            "z_threshold": round(self.z_threshold, 4),
            "anomalies": [a.to_dict() for a in self.anomalies],
        }


@dataclass(frozen=True)
class CouplingDriftReport:
    """System-environment coupling drift monitor report (#217)."""

    l1_divergence: float
    js_divergence: float
    drift_status: str
    top_drifting_keys: list[str]
    observer_script: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize coupling drift report to dictionary."""
        return {
            "l1_divergence": round(self.l1_divergence, 4),
            "js_divergence": round(self.js_divergence, 4),
            "drift_status": self.drift_status,
            "top_drifting_keys": list(self.top_drifting_keys),
            "observer_script": self.observer_script,
        }
