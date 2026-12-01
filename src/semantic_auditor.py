"""Transformer-style Scaled Dot-Product Attention semantic clause matcher & compliance auditor."""

from __future__ import annotations

from dataclasses import dataclass
import math
import re

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from src.standards_kb import STANDARDS_KB, StandardClause


@dataclass(frozen=True)
class AuditFinding:
    """Compliance evaluation result for one standard clause."""

    clause_id: str
    standard: str
    category: str
    severity: str
    title: str
    status: str  # "Covered" | "Missing / Unclear"
    attention_score: float
    matched_line: str
    clarification_question: str


def scaled_dot_product_attention(queries: np.ndarray, keys: np.ndarray) -> np.ndarray:
    """Compute Vaswani et al. (2017) scaled dot-product attention weights across clauses.

    Args:
        queries: Array of shape (n_queries, d_k) representing spec line embeddings.
        keys: Array of shape (n_keys, d_k) representing standard clause embeddings.

    Returns:
        Attention matrix of shape (n_queries, n_keys) where each row sums to 1.0.
    """
    d_k = max(1, keys.shape[1])
    # Multiply logits by temperature scale to sharpen sparse TF-IDF projections cleanly
    logits = (queries @ keys.T) * math.sqrt(float(d_k)) * 0.35
    logits = logits - np.max(logits, axis=1, keepdims=True)
    exp_logits = np.exp(logits)
    return exp_logits / np.sum(exp_logits, axis=1, keepdims=True)


def split_spec_lines(spec_text: str) -> list[str]:
    """Split specification text into non-empty normalized requirement lines."""
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in spec_text.splitlines()]
    return [ln for ln in lines if len(ln) >= 6]


class EngineeringSpecAuditor:
    """Audits technical machine specifications against DIN/EN ISO & CE standards."""

    def __init__(self, clauses: tuple[StandardClause, ...] = STANDARDS_KB) -> None:
        self.clauses = clauses
        clause_corpus = [
            f"{c.standard} {c.category} {c.title} {c.requirement_text} {' '.join(c.verification_keywords)}"
            for c in self.clauses
        ]
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), lowercase=True)
        self.clause_vectors = self.vectorizer.fit_transform(clause_corpus).toarray()

    def audit(self, spec_text: str) -> dict:
        """Run Scaled Dot-Product Attention alignment and compliance gap checks."""
        lines = split_spec_lines(spec_text)
        if not lines:
            lines = [spec_text.strip() or "Empty specification"]

        line_vectors = self.vectorizer.transform(lines).toarray()
        attn_matrix = scaled_dot_product_attention(line_vectors, self.clause_vectors)

        spec_lower = spec_text.lower()
        findings: list[AuditFinding] = []

        for j, clause in enumerate(self.clauses):
            col_scores = attn_matrix[:, j]
            best_line_idx = int(np.argmax(col_scores))
            best_attn = float(col_scores[best_line_idx])
            matched_line = lines[best_line_idx]

            keyword_hit = any(kw in spec_lower for kw in clause.verification_keywords)
            # Also check cosine similarity (dot product of L2-normalized TF-IDF vectors)
            max_cos = float(np.max(line_vectors @ self.clause_vectors[j]))
            is_covered = keyword_hit or max_cos >= 0.24

            findings.append(
                AuditFinding(
                    clause_id=clause.clause_id,
                    standard=clause.standard,
                    category=clause.category,
                    severity=clause.severity,
                    title=clause.title,
                    status="Covered" if is_covered else "Missing / Unclear",
                    attention_score=round(best_attn, 4),
                    matched_line=matched_line,
                    clarification_question=clause.clarification_question,
                )
            )

        covered_count = sum(1 for f in findings if f.status == "Covered")
        coverage_pct = round((covered_count / len(findings)) * 100.0, 1)
        critical_gaps = [f for f in findings if f.status != "Covered" and f.severity == "Critical"]

        return {
            "spec_lines": lines,
            "clause_ids": [c.clause_id for c in self.clauses],
            "clause_labels": [f"{c.clause_id}\n({c.standard.split('/')[0].strip()})" for c in self.clauses],
            "attention_matrix": attn_matrix,
            "findings": findings,
            "covered_count": covered_count,
            "total_clauses": len(findings),
            "coverage_pct": coverage_pct,
            "critical_gap_count": len(critical_gaps),
        }
