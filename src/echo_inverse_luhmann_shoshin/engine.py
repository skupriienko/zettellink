"""Core systems-theory, epistemic, and anomaly engines for echo-inverse-luhmann-shoshin."""

from __future__ import annotations

import math
import re
import statistics
from pathlib import Path

from .models import (
    CouplingDriftReport,
    LuhmannMirrorReport,
    ShoshinAnomaly,
    ShoshinScanReport,
    SteelmanReport,
)

# ---------------------------------------------------------------------------
# 1. #268 Echo Chamber Inverse: Steelman & Disconfirming Query Builder
# ---------------------------------------------------------------------------

_ABSOLUTE_RE = re.compile(
    r"\b(always|never|every|all|only|must|impossible|guaranteed|best|worst|zero)\b",
    re.IGNORECASE,
)


def build_steelman_inverse(claim: str) -> SteelmanReport:
    """Build a charitable steelman counter-hypothesis and disconfirming queries."""
    cleaned = claim.strip()
    if not cleaned:
        raise ValueError("Claim text must be non-empty")

    absolutes: list[str] = []
    for match in _ABSOLUTE_RE.finditer(cleaned):
        token = match.group(1).lower()
        if token not in absolutes:
            absolutes.append(token)

    assumptions: list[str] = [
        "Assumes boundary conditions remain stationary across scale and load.",
        "Assumes second-order coordination or maintenance costs do not outweigh local gains.",
    ]
    if absolutes:
        assumptions.append(
            f"Universalizes claim via quantifier(s): {', '.join(absolutes)}."
        )

    softened = _ABSOLUTE_RE.sub("often", cleaned)
    steelman = (
        f"While '{softened}' holds under favorable baseline conditions, "
        "in regimes with tight coupling, resource contention, or shifting constraints, "
        "the opposite strategy can outperform on total lifecycle cost and reliability."
    )

    core_phrase = re.sub(r"[^\w\s-]", "", cleaned)[:64].strip()
    queries = [
        f'"{core_phrase}" failure modes OR postmortem',
        f'"{core_phrase}" counterexample benchmark',
        f'when "{core_phrase}" degrades latency OR cost',
        f'alternatives to "{core_phrase}" under high load',
    ]

    strength = min(1.0, 0.45 + 0.15 * len(absolutes) + (0.1 if len(cleaned) > 40 else 0.0))
    return SteelmanReport(
        original_claim=cleaned,
        detected_absolutes=absolutes,
        implicit_assumptions=assumptions,
        steelman_counter_hypothesis=steelman,
        disconfirming_queries=queries,
        inversion_strength=strength,
    )


# ---------------------------------------------------------------------------
# 2. #209 Luhmann's Mirror: 2nd-Order Blind-Spot & Isolated-Note Detector
# ---------------------------------------------------------------------------

_WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
_MDLINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+\.md)(?:#[^)]*)?\)")


def audit_luhmann_mirror(vault_path: Path) -> LuhmannMirrorReport:
    """Audit a markdown/Zettelkasten vault for isolated notes, sinks, and broken links."""
    if not vault_path.exists():
        raise FileNotFoundError(f"Vault path does not exist: {vault_path}")

    md_files = sorted(vault_path.rglob("*.md"))
    stems: dict[str, Path] = {p.stem.lower(): p for p in md_files}
    rel_names: dict[str, str] = {
        p.stem.lower(): str(p.relative_to(vault_path)) for p in md_files
    }

    out_edges: dict[str, set[str]] = {k: set() for k in stems}
    in_edges: dict[str, set[str]] = {k: set() for k in stems}
    broken_links: list[str] = []
    total_edges = 0

    for stem, md_file in stems.items():
        content = md_file.read_text(encoding="utf-8", errors="replace")
        targets: list[str] = []
        targets.extend(m.group(1).strip() for m in _WIKILINK_RE.finditer(content))
        targets.extend(Path(m.group(1).strip()).stem for m in _MDLINK_RE.finditer(content))

        for raw_target in targets:
            norm = Path(raw_target).stem.lower()
            if norm in stems:
                if norm != stem and norm not in out_edges[stem]:
                    out_edges[stem].add(norm)
                    in_edges[norm].add(stem)
                    total_edges += 1
            else:
                broken_ref = f"{rel_names[stem]} -> {raw_target}"
                if broken_ref not in broken_links:
                    broken_links.append(broken_ref)

    isolated = sorted(
        rel_names[k] for k in stems if not out_edges[k] and not in_edges[k]
    )
    sinks = sorted(
        rel_names[k] for k in stems if in_edges[k] and not out_edges[k]
    )

    total_notes = len(md_files)
    blind_spot_ratio = len(isolated) / max(1, total_notes)

    recommendations: list[str] = []
    if isolated:
        recommendations.append(
            f"Link {len(isolated)} isolated note(s) into index/MOC hubs to eliminate blind spots."
        )
    if broken_links:
        recommendations.append(
            f"Repair or create targets for {len(broken_links)} broken cross-reference(s)."
        )
    if sinks:
        recommendations.append(
            f"Add outbound synthesis links from {len(sinks)} sink note(s) to close feedback loops."
        )

    return LuhmannMirrorReport(
        vault_path=str(vault_path),
        total_notes=total_notes,
        total_edges=total_edges,
        isolated_notes=isolated,
        sink_notes=sinks,
        broken_links=broken_links,
        blind_spot_ratio=blind_spot_ratio,
        recommendations=recommendations,
    )


# ---------------------------------------------------------------------------
# 3. #211 Shoshin Anomaly Scanner: Prior-Free Distribution Anomaly Scanner
# ---------------------------------------------------------------------------


def _shannon_entropy_bits(values: list[float], bins: int = 8) -> float:
    if len(values) <= 1:
        return 0.0
    lo, hi = min(values), max(values)
    if hi == lo:
        return 0.0
    counts = [0] * bins
    span = hi - lo
    for val in values:
        idx = min(bins - 1, int(((val - lo) / span) * bins))
        counts[idx] += 1
    total = len(values)
    entropy = 0.0
    for count in counts:
        if count > 0:
            p = count / total
            entropy -= p * math.log2(p)
    return entropy


def scan_shoshin_anomalies(
    values: list[float],
    z_threshold: float = 3.5,
) -> ShoshinScanReport:
    """Detect distribution anomalies without prior assumptions via median/MAD."""
    if not values:
        raise ValueError("At least one numeric observation is required")
    if z_threshold <= 0.0:
        raise ValueError("z_threshold must be > 0")

    med = float(statistics.median(values))
    abs_devs = [abs(v - med) for v in values]
    mad = float(statistics.median(abs_devs))
    mean_ad = sum(abs_devs) / len(abs_devs)

    anomalies: list[ShoshinAnomaly] = []
    for idx, val in enumerate(values):
        diff = val - med
        if mad > 0.0:
            mod_z = 0.6745 * diff / mad
        elif mean_ad > 0.0:
            mod_z = diff / (1.2533 * mean_ad)
        else:
            mod_z = 0.0

        if abs(mod_z) >= z_threshold:
            anomalies.append(
                ShoshinAnomaly(
                    index=idx,
                    value=float(val),
                    modified_z=mod_z,
                    direction="high" if mod_z > 0 else "low",
                )
            )

    entropy = _shannon_entropy_bits(values)
    return ShoshinScanReport(
        sample_count=len(values),
        median=med,
        mad=mad,
        shannon_entropy=entropy,
        z_threshold=z_threshold,
        anomalies=anomalies,
    )


# ---------------------------------------------------------------------------
# 4. #217 Luhmann_observer.sh: System-Environment Coupling Drift Monitor
# ---------------------------------------------------------------------------


def _normalize_dist(raw: dict[str, float], keys: list[str]) -> dict[str, float]:
    cleaned: dict[str, float] = {}
    for k in keys:
        val = float(raw.get(k, 0.0))
        if val < 0.0:
            raise ValueError(f"Distribution weight for '{k}' must be >= 0")
        cleaned[k] = val
    total = sum(cleaned.values())
    if total <= 0.0:
        uniform = 1.0 / max(1, len(keys))
        return {k: uniform for k in keys}
    return {k: cleaned[k] / total for k in keys}


def _render_observer_script(
    l1_div: float,
    js_div: float,
    threshold: float,
    status: str,
) -> str:
    return (
        "#!/usr/bin/env bash\n"
        "set -euo pipefail\n\n"
        f"# Luhmann 2nd-order coupling monitor (status={status})\n"
        f'L1_DIV="{l1_div:.4f}"\n'
        f'JS_DIV="{js_div:.4f}"\n'
        f'THRESHOLD="{threshold:.4f}"\n'
        'echo "[luhmann-observer] l1=${L1_DIV} js=${JS_DIV} threshold=${THRESHOLD}"\n'
        f'if [ "{status}" = "DRIFT_ALERT" ]; then\n'
        '  echo "[luhmann-observer] coupling drift exceeded threshold" >&2\n'
        "  exit 1\n"
        "fi\n"
    )


def monitor_coupling_drift(
    system_dist: dict[str, float],
    env_dist: dict[str, float],
    drift_threshold: float = 0.25,
) -> CouplingDriftReport:
    """Measure system-environment coupling drift via L1 and Jensen-Shannon divergence."""
    keys = sorted(set(system_dist.keys()) | set(env_dist.keys()))
    if not keys:
        raise ValueError("At least one coupling dimension key is required")
    if not 0.0 < drift_threshold <= 1.0:
        raise ValueError("drift_threshold must be in (0.0, 1.0]")

    p = _normalize_dist(system_dist, keys)
    q = _normalize_dist(env_dist, keys)

    l1_div = 0.5 * sum(abs(p[k] - q[k]) for k in keys)
    js_div = 0.0
    for k in keys:
        m = 0.5 * (p[k] + q[k])
        if p[k] > 0.0 and m > 0.0:
            js_div += 0.5 * p[k] * math.log2(p[k] / m)
        if q[k] > 0.0 and m > 0.0:
            js_div += 0.5 * q[k] * math.log2(q[k] / m)

    ranked_keys = sorted(keys, key=lambda k: (-abs(p[k] - q[k]), k))
    status = "DRIFT_ALERT" if js_div >= drift_threshold or l1_div >= drift_threshold else "COUPLED"
    script = _render_observer_script(l1_div, js_div, drift_threshold, status)

    return CouplingDriftReport(
        l1_divergence=l1_div,
        js_divergence=js_div,
        drift_status=status,
        top_drifting_keys=ranked_keys[:5],
        observer_script=script,
    )
