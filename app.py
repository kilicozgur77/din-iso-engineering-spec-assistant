"""Interactive Streamlit DIN / EN ISO & Machinery Directive Spec Compliance Auditor."""

import pandas as pd
import streamlit as st

from src.semantic_auditor import EngineeringSpecAuditor
from src.standards_kb import SAMPLE_SPECS

st.set_page_config(page_title="DIN / ISO Spec Compliance AI", page_icon="📋", layout="wide")
st.title("📋 Machinery Directive & DIN EN ISO Specification Compliance Assistant")
st.caption("Dipl.-Ing. (TU) Özgür Kılıç | Scaled Dot-Product Attention Clause Alignment & CE / ISO Risk Gap Auditor")


@st.cache_resource
def load_auditor() -> EngineeringSpecAuditor:
    return EngineeringSpecAuditor()


auditor = load_auditor()

with st.sidebar:
    st.header("Specification Input")
    preset = st.selectbox("Load Sample RFQ / Spec", list(SAMPLE_SPECS.keys()))

spec_text = st.text_area("Machine Technical Specification (Lastenheft / RFQ)", value=SAMPLE_SPECS[preset], height=160)
result = auditor.audit(spec_text)

c1, c2, c3 = st.columns(3)
c1.metric("Standards Coverage", f"{result['coverage_pct']:.1f}%", f"{result['covered_count']}/{result['total_clauses']} Clauses")
c2.metric("Critical Safety Gaps", str(result["critical_gap_count"]), delta="Pass" if result["critical_gap_count"] == 0 else "Action Required", delta_color="normal" if result["critical_gap_count"] == 0 else "inverse")
c3.metric("Release Readiness", "✅ READY FOR RFQ" if result["coverage_pct"] >= 80.0 and result["critical_gap_count"] == 0 else "⚠️ CLARIFICATION NEEDED")

rows = [
    {
        "Clause": f.clause_id,
        "Standard": f.standard,
        "Severity": f.severity,
        "Status": f.status,
        "Attention": f.attention_score,
        "Recommended Clarification": "—" if f.status == "Covered" else f.clarification_question,
    }
    for f in result["findings"]
]
st.subheader("Compliance Audit Findings & Supplier Clarification Checklist")
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.subheader("Scaled Dot-Product Attention Matrix (Spec Lines × Standard Clauses)")
attn_df = pd.DataFrame(
    result["attention_matrix"],
    index=[f"Line {i+1}: {ln[:42]}..." if len(ln) > 42 else f"Line {i+1}: {ln}" for i, ln in enumerate(result["spec_lines"])],
    columns=result["clause_ids"],
)
st.dataframe(attn_df.style.format("{:.3f}"), use_container_width=True)
