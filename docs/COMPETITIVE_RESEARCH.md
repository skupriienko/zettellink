# Competitive Research: zettellink

**Document Type:** Local-First PKM, Zettelkasten & Knowledge-Graph Tooling Analysis  
**Target System:** `zettellink` — zero-dependency Python (`>=3.11`) auditor combining inverse steelman counter-hypotheses, Luhmann second-order vault blind-spot audits, Shoshin prior-free median/MAD anomaly scanning, and coupling drift L1 divergence monitoring.

---

## 1. Executive Summary

Local-first Markdown knowledge management tools—**Obsidian**, **Logseq**, **Foam**, **Dendron**, and **`zk`**—excel at note authoring, bidirectional `[[wikilink]]` navigation, and interactive visual graph views. However, they are built primarily for *writing and browsing* notes rather than **automated epistemic auditing** in CI/CD or agent MCP pipelines.

`zettellink` complements those editors as a **zero-runtime-dependency headless auditor**: checking vault blind spots (`audit_luhmann_mirror`), generating inverse steelman counter-hypotheses (`build_steelman_inverse`), detecting prior-free outliers via robust median/MAD z-scores (`scan_shoshin_anomalies`), and quantifying distribution drift via L1 divergence (`monitor_coupling_drift`).

---

## 2. Key Research Findings

1. **Logseq (~46k+ GitHub stars) leads open-source block-based outliner PKM.** It supports Markdown, Org-mode, local SQLite storage, daily journaling, PDF annotation, and spatial knowledge graphs inside an Electron desktop/web app.
   - Source: https://github.com/logseq/logseq
2. **Obsidian dominates polished local Markdown PKM and community plugins.** While the core desktop app is proprietary for commercial use, its local-first `[[wikilink]]` vault format and interactive graph view define the de facto standard for Markdown note networks.
   - Source: https://obsidian.md/
3. **Foam (~17k+ GitHub stars) turns VS Code into a minimalist Zettelkasten workbench.** Using plain Markdown and Git version control, it provides developer-friendly backlinking and graph visualization without a separate desktop app.
   - Source: https://github.com/foambubble/foam
4. **Dendron (~7k–8k+ GitHub stars) emphasizes hierarchical schemas for large note bases.** Its dot-notation hierarchy (`project.work.todo`) and schema rules scale structured developer documentation inside VS Code.
   - Source: https://github.com/dendronhq/dendron
5. **`zk` (`zk-org/zk`) provides a fast headless Go CLI + LSP for terminal Zettelkasten.** It integrates into Neovim, Emacs, VS Code, and Zed for fuzzy search, tag filtering, and automatic backlink tracking.
   - Source: https://github.com/zk-org/zk
6. **Median Absolute Deviation (MAD) resists outlier masking compared to mean/standard deviation.** Using robust median/MAD z-scores (`scan_shoshin_anomalies`) detects sharp spikes accurately even when extreme values skew classical statistics.
   - Source: https://en.wikipedia.org/wiki/Median_absolute_deviation

---

## 3. Competitor Profiles

### 3.1 Logseq (`logseq/logseq`)

- **Architecture:** Open-source Electron/web block-based outliner supporting Markdown, Org-mode, and SQLite.
- **Strengths:** Deep daily journaling, block references, PDF annotation, flashcards, and large open-source community (~46k+ stars).
- **Gaps vs `zettellink`:** Heavy desktop app; no steelman counter-hypothesis builder, median/MAD anomaly scanner, L1 drift monitor, or Stdio MCP server.
- **Source:** https://github.com/logseq/logseq

### 3.2 Obsidian (`obsidian.md`)

- **Architecture:** Local-first Electron app over plain Markdown folders with rich plugin/theme ecosystem.
- **Strengths:** Polished interactive graph view, Canvas, mobile apps, and massive community plugin catalog.
- **Gaps vs `zettellink`:** Proprietary commercial license; no built-in zero-dep CLI/MCP epistemic auditor or statistical drift/anomaly suite.
- **Source:** https://obsidian.md/

### 3.3 Foam (`foambubble/foam`)

- **Architecture:** VS Code extension pack built on plain Markdown and Git.
- **Strengths:** Seamless IDE integration for developers, lightweight templates, and graph visualization (~17k+ stars).
- **Gaps vs `zettellink`:** Editor-bound; no automated headless blind-spot/steelman/anomaly auditing.
- **Source:** https://github.com/foambubble/foam

### 3.4 Dendron (`dendronhq/dendron`)

- **Architecture:** VS Code hierarchical note-taking system using dot-notation and YAML schemas.
- **Strengths:** Scales large technical knowledge bases with strict hierarchy and refactoring tools (~7k–8k+ stars).
- **Gaps vs `zettellink`:** Focused on hierarchical authoring rather than prior-free anomaly scanning or L1 coupling drift.
- **Source:** https://github.com/dendronhq/dendron

### 3.5 `zk` (`zk-org/zk`)

- **Architecture:** Fast Go CLI and Language Server Protocol (LSP) backend for plain-text Zettelkasten vaults.
- **Strengths:** Lightweight terminal workflow compatible with Neovim, Emacs, VS Code, and Zed.
- **Gaps vs `zettellink`:** Focused on indexing and navigation rather than steelman inversion, MAD anomaly detection, or L1 drift monitoring.
- **Source:** https://github.com/zk-org/zk

---

## 4. Multi-Dimensional Comparison Matrix

| Dimension | `zettellink` | `Obsidian` | `Logseq` | `Foam` | `Dendron` | `zk` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Inverse steelman counter-hyp.** | Built-in | Plugin | No | No | No | No |
| **Luhmann mirror / blind spots** | Built-in | Graph UI | Graph UI | Graph UI | Schema | CLI links |
| **Median/MAD anomaly scan** | Built-in | No | No | No | No | No |
| **Coupling drift L1 divergence** | Built-in | No | No | No | No | No |
| **Interactive note editing UI** | No (CLI/MCP) | Built-in | Built-in | VS Code | VS Code | LSP/editor |
| **Visual graph exploration** | No (JSON) | Built-in | Built-in | Built-in | Built-in | No |
| **Stdio MCP server** | Built-in | Plugin | No | No | No | No |
| **Runtime dependencies** | `0` (stdlib) | Electron | Electron | VS Code | VS Code | Go binary |
| **Open-source license** | Apache-2.0 | Proprietary | AGPL-3.0 | MIT | Apache-2.0 | GPL-3.0 |

---

## 5. When Competitors Are Strictly Superior

- Choose **Obsidian** for polished cross-platform Markdown editing, interactive graph exploration, Canvas, and plugin extensibility.
- Choose **Logseq** for open-source block-based outlining, daily journaling, and integrated PDF annotation.
- Choose **Foam** or **Dendron** for editing Git-backed Markdown vaults directly inside VS Code.
- Choose **`zk`** for fast terminal/LSP Zettelkasten note creation, tagging, and fuzzy navigation in Neovim or Emacs.

---

## 6. Hybrid Knowledge-Vault Workflow

1. Author and link notes daily in **Obsidian**, **Logseq**, **Foam**, **Dendron**, or **`zk`**.
2. Run **`zettellink`** headlessly in CI (or via `zettellink-mcp`) to audit isolated notes (`mirror`), challenge absolute claims (`steelman`), scan numeric series for outliers (`shoshin`), and detect coupling drift (`observer`).

---

## 7. Verification & Benchmark Posture

`zettellink` publishes no fabricated competitor benchmarks. Local checks verify deterministic steelman generation, `[[wikilink]]` vault parsing, median/MAD z-score anomaly detection, and L1 divergence calculations.

---

## 8. Verified Primary Sources

- https://github.com/logseq/logseq
- https://obsidian.md/
- https://github.com/foambubble/foam
- https://github.com/dendronhq/dendron
- https://github.com/zk-org/zk
- https://en.wikipedia.org/wiki/Median_absolute_deviation

---

## 9. Maintenance & Re-Evaluation Triggers

- Re-evaluate `audit_luhmann_mirror()` link parsing if vaults adopt alternate cross-link syntaxes beyond `[[wikilink]]`.
- Keep honest boundary notes that `zettellink` is neither a full-text vector database nor a real-time APM time-series store.

---

## 10. Quick Subcommand Reference

| Subcommand | Module | Key Output |
| :--- | :--- | :--- |
| `zettellink steelman` | `engine.py` | Inverse counter-hypothesis |
| `zettellink mirror` | `engine.py` | `total_notes`, isolated notes, blind spots |
| `zettellink shoshin` | `engine.py` | Median/MAD z-score anomalies |
| `zettellink observer` | `engine.py` | L1 coupling drift status |
