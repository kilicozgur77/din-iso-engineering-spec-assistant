"""Benchmark spec compliance across sample RFQs and export Attention & Audit charts."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from src.semantic_auditor import EngineeringSpecAuditor
from src.standards_kb import SAMPLE_SPECS

ASSETS_DIR = Path(__file__).parent / "assets"


def _plot_attention_heatmap(auditor: EngineeringSpecAuditor, out_path: Path) -> None:
    """Visualize Scaled Dot-Product Attention mapping spec lines to DIN/EN ISO clauses."""
    spec_text = SAMPLE_SPECS["Pneumatic Conveying Line (Well-Specified Turnkey)"]
    result = auditor.audit(spec_text)
    attn = result["attention_matrix"]

    short_lines = [
        "1. Turnkey CE / 2006/42/EC",
        "2. ISO 12100 & ISO 13849-1 PLd",
        "3. P&ID ISO 10628 / DIN 28000",
        "4. ATEX 2014/34/EU Zone 21",
        "5. 3.1 Certs, Tol., FAT/SAT & Manual",
    ]
    clause_labels = [lbl.replace("\n", " ") for lbl in result["clause_labels"]]

    fig, ax = plt.subplots(figsize=(12.2, 5.2), dpi=160)
    im = ax.imshow(attn, cmap="YlGnBu", aspect="auto", vmin=0.0, vmax=float(np.max(attn)))

    ax.set_xticks(range(len(clause_labels)), clause_labels, rotation=28, ha="right", fontsize=8.8)
    ax.set_yticks(range(len(short_lines)), short_lines, fontsize=9.2)

    for r in range(attn.shape[0]):
        for c in range(attn.shape[1]):
            val = attn[r, c]
            ax.text(
                c,
                r,
                f"{val:.2f}",
                ha="center",
                va="center",
                fontsize=8.5,
                fontweight="bold" if val >= 0.20 else "normal",
                color="white" if val > np.max(attn) * 0.58 else "#0f172a",
            )

    fig.colorbar(im, ax=ax, label="Softmax Attention Weight")
    ax.set_title(
        "Scaled Dot-Product Attention Alignment: Specification Clauses vs. DIN / EN ISO Standards",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )
    plt.tight_layout()
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def _plot_audit_comparison(auditor: EngineeringSpecAuditor, out_path: Path) -> dict:
    """Compare compliance coverage (%) and missing critical clauses across 4 machine RFQs."""
    names = [
        "Pneumatic\nTurnkey Spec",
        "Coastal Shading\nDrive Assembly",
        "PVD Vacuum\nDraft RFQ",
        "Pneumatic\nIncomplete Draft",
    ]
    keys = [
        "Pneumatic Conveying Line (Well-Specified Turnkey)",
        "Automated Coastal Shading & Drive Assembly (Partial)",
        "PVD Vacuum Coating Plant (Draft RFQ)",
        "Pneumatic Bulk Conveying System (Incomplete Draft)",
    ]

    coverages = []
    crit_gaps = []
    audit_records = {}

    for label, key in zip(names, keys):
        res = auditor.audit(SAMPLE_SPECS[key])
        coverages.append(res["coverage_pct"])
        crit_gaps.append(res["critical_gap_count"])
        audit_records[key] = {
            "coverage_pct": res["coverage_pct"],
            "covered_clauses": res["covered_count"],
            "total_clauses": res["total_clauses"],
            "critical_gap_count": res["critical_gap_count"],
        }

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6), dpi=160)

    colors1 = ["#16a34a" if c >= 85 else "#ea580c" if c >= 40 else "#dc2626" for c in coverages]
    bars1 = ax1.bar(names, coverages, color=colors1, width=0.52, edgecolor="#0f172a")
    ax1.axhline(80.0, color="#15803d", linestyle="--", linewidth=1.2, label="RFQ Release Target (80%)")
    ax1.set_ylim(0, 118)
    ax1.set_ylabel("Standard Coverage (%)")
    ax1.set_title("CE / DIN / EN ISO Specification Coverage Score", fontweight="bold")
    ax1.legend(loc="upper right", fontsize=8.5)
    ax1.grid(axis="y", alpha=0.25)
    for b, v in zip(bars1, coverages):
        ax1.text(b.get_x() + b.get_width() / 2.0, v + 2.5, f"{v:.1f}%", ha="center", fontweight="bold", fontsize=9.5)

    colors2 = ["#16a34a" if g == 0 else "#dc2626" for g in crit_gaps]
    bars2 = ax2.bar(names, crit_gaps, color=colors2, width=0.52, edgecolor="#0f172a")
    ax2.set_ylim(0, max(crit_gaps) + 1.2)
    ax2.set_ylabel("Missing Critical Clauses (Count)")
    ax2.set_title("Missing Critical Clauses (2006/42/EC, ISO 12100/13849)", fontweight="bold", fontsize=10.5)
    ax2.grid(axis="y", alpha=0.25)
    for b, v in zip(bars2, crit_gaps):
        ax2.text(b.get_x() + b.get_width() / 2.0, v + 0.08, str(v), ha="center", fontweight="bold", fontsize=9.5)

    plt.tight_layout()
    fig.savefig(out_path, dpi=160)
    plt.close(fig)
    return audit_records


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    auditor = EngineeringSpecAuditor()

    _plot_attention_heatmap(auditor, ASSETS_DIR / "01_attention_clause_heatmap.png")
    records = _plot_audit_comparison(auditor, ASSETS_DIR / "02_compliance_audit_summary.png")

    metrics = {
        "total_standard_clauses": len(auditor.clauses),
        "sample_rfqs_audited": len(records),
        "audit_results": records,
    }
    (ASSETS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
