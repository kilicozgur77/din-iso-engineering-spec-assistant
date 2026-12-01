"""Unit tests for Scaled Dot-Product Attention math and DIN/EN ISO spec auditing."""

import numpy as np

from src.semantic_auditor import EngineeringSpecAuditor, scaled_dot_product_attention
from src.standards_kb import SAMPLE_SPECS


def test_scaled_dot_product_attention_rows_sum_to_one() -> None:
    q = np.array([[1.0, 0.2, 0.0], [0.0, 0.9, 0.1]])
    k = np.array([[1.0, 0.1, 0.0], [0.0, 1.0, 0.0], [0.2, 0.2, 0.8]])
    attn = scaled_dot_product_attention(q, k)
    assert attn.shape == (2, 3)
    assert np.allclose(np.sum(attn, axis=1), np.ones(2), atol=1e-6)
    assert np.argmax(attn[0]) == 0
    assert np.argmax(attn[1]) == 1


def test_auditor_distinguishes_turnkey_spec_from_incomplete_draft() -> None:
    auditor = EngineeringSpecAuditor()
    full_res = auditor.audit(SAMPLE_SPECS["Pneumatic Conveying Line (Well-Specified Turnkey)"])
    draft_res = auditor.audit(SAMPLE_SPECS["Pneumatic Bulk Conveying System (Incomplete Draft)"])

    assert full_res["coverage_pct"] >= 85.0
    assert full_res["critical_gap_count"] == 0
    assert draft_res["coverage_pct"] < 50.0
    assert draft_res["critical_gap_count"] >= 2
