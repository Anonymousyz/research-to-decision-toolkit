"""Render declared decision context without inferring missing information."""
from __future__ import annotations


def decision_context_lines(doc: dict) -> list[str]:
    lines: list[str] = []
    sections = (
        ("Decision context", doc, (
            ("decision_body", "Decision-making body"), ("deadline", "Deadline"),
            ("default_outcome", "Default outcome"), ("why_now", "Why now"),
            ("boundaries", "Boundaries"), ("out_of_scope", "Out of scope"))),
        ("Alternatives and trade-offs", doc.get("decision_review", {}), (
            ("alternatives", "Alternatives"), ("decision_criteria", "Decision criteria"),
            ("affected_stakeholders", "Affected stakeholders"),
            ("reversibility", "Reversibility"), ("key_cost_or_tradeoff", "Key cost or trade-off"),
            ("premortem_failure", "Pre-mortem failure"))),
        ("Uncertainties", doc, (("uncertainties", "Open uncertainties"),)),
        ("Artifact and acceptance", doc.get("artifact", {}), (
            ("form", "Form"), ("owner", "Artifact owner"), ("readers", "Readers"),
            ("channels", "Distribution channels"), ("survives_author", "Continuity"),
            ("acceptance_criteria", "Acceptance criteria"))),
        ("Feedback and reconsideration", doc.get("feedback", {}), (
            ("channels", "Feedback channels"), ("owner", "Feedback owner"),
            ("log_filled", "Feedback log filled (declared)"), ("checkin_date", "Check-in date"),
            ("review_question", "Review question"), ("next_move_threshold", "Next-move threshold"))),
    )
    for title, values, fields in sections:
        lines.extend(["", f"## {title}", ""])
        for key, label in fields:
            value = values.get(key)
            if isinstance(value, list):
                lines.extend([f"### {label}", ""])
                lines.extend([f"- {item}" for item in value] or ["- Not declared"])
                lines.append("")
            elif isinstance(value, bool):
                lines.append(f"- {label}: {'yes' if value else 'no'}")
            else:
                text = value if isinstance(value, str) and value.strip() else "Not declared"
                lines.append(f"- {label}: {text}")
    return lines
