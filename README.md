# Machinery Directive & DIN EN ISO Spec Compliance Assistant

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Attention AI](https://img.shields.io/badge/NLP-Scaled%20Dot--Product%20Attention-2563eb?style=flat-square)](#1-scaled-dot-product-attention-clause-alignment)
[![Compliance](https://img.shields.io/badge/Standards-2006%2F42%2FEC%20%7C%20ISO%2012100%20%7C%2013849--1-0f172a?style=flat-square)](#system-architecture)
[![Streamlit](https://img.shields.io/badge/Streamlit-RFQ%20Auditor-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Tests](https://img.shields.io/badge/Pytest-2%2F2%20Passing-16a34a?style=flat-square&logo=pytest&logoColor=white)](#quickstart--verification)

> **Author:** [Dipl.-Ing. (TU) Özgür Kılıç](https://github.com/kilicozgur77) — Senior Mechanical Engineer | Head of Design & Project Management  
> **Credentials & Domain Applied:** 25+ Years Machinery Compliance & Global Sourcing (`2006/42/EC`, `EN ISO 12100`, `EN ISO 13849-1`, `DIN EN ISO 10628`) · University of Freiburg (*Deep Learning II: Attention & Transformers*) · Google Developer Program

---

## Engineering Motivation & Business Value

In turnkey plant engineering and international technical procurement (RFQs / *Lastenhefte*), missing safety, ATEX, or P&ID clauses discovered *after* contract award trigger expensive change orders, delayed FAT/SAT sign-offs, and CE compliance holds.

This project applies **Transformer-style Scaled Dot-Product Attention** ($\text{softmax}(Q K^T / \sqrt{d_k})$) to align incoming technical specification clauses against an engineered regulatory knowledge base—automatically computing:
1. **Standard Coverage Score (%)** across 8 critical machinery & plant engineering clauses (`2006/42/EC`, `EN ISO 12100`, `EN ISO 13849-1`, `DIN EN ISO 10628`, `ATEX 2014/34/EU`, `DIN ISO 2768`, `FAT/SAT`, `EN IEC 82079-1`),
2. **Explainable Attention Heatmaps** linking each RFQ line item to its governing regulatory clause,
3. **Structured Supplier Clarification Checklists** for every missing or ambiguous requirement before PO release.

---

## System Architecture

```mermaid
flowchart LR
    A["Machine Spec / RFQ<br/>(Lastenheft Line Items)"] --> B["TF-IDF Semantic Projection<br/>(Query Embeddings Q)"]
    C["DIN / EN ISO & CE KB<br/>(8 Regulatory Clauses)"] --> D["Clause Embeddings<br/>(Key Matrix K)"]
    B --> E["Scaled Dot-Product Attention<br/>softmax(Q K^T / sqrt(d_k))"]
    D --> E
    E --> F["Coverage Score, Critical Gaps<br/>& Supplier Clarification Checklist"]
```

| Module | Responsibility |
| :--- | :--- |
| [`src/standards_kb.py`](src/standards_kb.py) | Curated knowledge base of 8 regulatory clauses (`2006/42/EC`, `EN ISO 12100`, `EN ISO 13849-1`, `DIN EN ISO 10628`, `ATEX`, `GD&T`, `FAT/SAT`, `EN IEC 82079-1`) and 4 realistic RFQ presets |
| [`src/semantic_auditor.py`](src/semantic_auditor.py) | Vaswani et al. (2017) `scaled_dot_product_attention()` alignment engine and `EngineeringSpecAuditor` compliance gap detector |
| [`generate_report.py`](generate_report.py) | Benchmarks all 4 industrial machine RFQs, exports `assets/metrics.json`, and generates Attention & Audit Summary figures |
| [`app.py`](app.py) | Interactive Streamlit RFQ Compliance Auditor with live text editing, gap table, and attention matrix viewer |
| [`tests/test_auditor.py`](tests/test_auditor.py) | Automated tests verifying softmax row normalization, attention alignment, and turnkey vs. incomplete RFQ separation |

---

## Visual Diagnostics & Verified Benchmark Results

### 1. Scaled Dot-Product Attention Clause Alignment
The attention matrix aligns every line item of the turnkey pneumatic conveying specification cleanly onto its governing regulatory clauses (`0.91` on `MD-01`, `0.48 + 0.37` on `ISO 12100 / 13849-1`, `0.84` on `DIN EN ISO 10628`, `0.93` on `ATEX 2014/34/EU`):

![Attention Clause Heatmap](assets/01_attention_clause_heatmap.png)

### 2. Multi-RFQ Compliance Audit & Critical Safety Gap Summary
Auditing 4 industrial machine specifications cleanly flags missing critical safety clauses (`1` to `3` gaps) on incomplete drafts before procurement release:

![Compliance Audit Summary](assets/02_compliance_audit_summary.png)

### Quantitative Audit Summary (`assets/metrics.json`)

| Specification Audited | Standard Coverage | Covered Clauses | Missing Critical Clauses |
| :--- | :---: | :---: | :---: |
| **Pneumatic Conveying Line (Well-Specified Turnkey)** | **100.0%** | `8 / 8` | **`0`** |
| **Automated Coastal Shading & Drive Assembly (Partial)** | **50.0%** | `4 / 8` | **`1`** |
| **PVD Vacuum Coating Plant (Draft RFQ)** | **37.5%** | `3 / 8` | **`2`** |
| **Pneumatic Bulk Conveying System (Incomplete Draft)** | **37.5%** | `3 / 8` | **`3`** |

---

## Quickstart & Verification

```bash
# 1. Create virtual environment & install dependencies
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. Run automated unit tests (2/2 tests)
pytest -v

# 3. Reproduce metrics and Attention audit charts
python generate_report.py

# 4. Launch interactive Streamlit Spec Compliance Auditor
streamlit run app.py
```
