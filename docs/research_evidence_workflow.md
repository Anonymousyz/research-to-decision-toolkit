# Research & Evidence Workflow (Collect → Communicate)

> **中文摘要**：本页补齐 R2D 在“问题进入 `decision_brief.json` 之前”的完整研究操作链：按 **搜集（Collect）→ 分析（Analyze）→ 纳入与裁决（Validate & Decide）→ 逻辑梳理（Structure）→ 视觉呈现（Communicate）** 五步推进，配 **A/B/C/D 四级证据可信性评级**（针对当前主张的支持程度，不按机构名称自动授级）、**同级来源冲突裁决规则**与**图表—证据映射表**。本指南是手工研究辅助文档，不改变 `r2d` CLI 既有的 24 分结构契约。

This workflow complements the `r2d` CLI by defining what happens **before** claims are entered into a decision brief. It does not alter the canonical 24-point CLI score or three-veto contract.

## 1. Five-stage research workflow

| Stage | Primary output | Core discipline | Completion signal |
| --- | --- | --- | --- |
| **1. Collect（搜集）** | Versioned source pack + draft evidence log | Define time window, geography, unit, tax/scope basis; separate required primary sources (law, official stats, standards, audited filings, original papers) from optional media leads | Required evidence gathered; missing gaps and their limits recorded; reposts never counted as independent sources |
| **2. Analyze（分析）** | Analytical notes + reproducible math | Separate facts from causal hypotheses; align denominators, units, base years, and sample windows before comparing; state uncertainty as defensible ranges or explicit unknowns | Key calculations reproducible; unquantifiable uncertainty marked unknown rather than guessed |
| **3. Validate & Decide（纳入与裁决）** | Included / excluded log + conflict notes | Rate key claims A/B/C/D; log inclusion/exclusion reasons and resolve conflicting sources explicitly instead of silently picking one | Every key claim maps to applicable evidence; unresolved conflicts reduce claim strength or pause judgment |
| **4. Structure（逻辑梳理）** | Problem tree + conclusion tree | Break the main question into testable sub-questions; link every conclusion branch to at least one A/B-rated piece of evidence | Zero dangling conclusions; every section title states a verifiable question |
| **5. Communicate（视觉呈现）** | Figure list + report/deck | Define the takeaway sentence before choosing a chart; label every figure with unit, scope, time window, and source footnote | Every figure ID (`F-<PROJ>-01`) maps back to Evidence IDs (`E-YYYY-MMDD-NNN`) |

## 2. Four-tier evidence credibility rating (claim-specific)

Rate how strongly an item supports **this specific claim**—never grant an automatic grade from institutional prestige alone. Separate provenance, methodology, and applicability.

- **A (High):** Primary source verified, scope matches the current claim, methods/records inspectable, key limitations checked. Can bear a core claim.
- **B (Moderate-High):** Source and main method verified with stated limitations; claim strength must stay within those limits, supplemented when stakes are high.
- **C (Moderate):** Method, representativeness, conflict of interest, or applicability remains unclear. Supporting clue only—never carries a major conclusion alone.
- **D (Low):** Unverifiable provenance, unconfirmed assertion, or clear mismatch with the question. Lead only; excluded from core conclusions.

## 3. Resolving same-tier source conflicts

1. **Two official sources disagree:** Check scope, statistical definition, time window, and legal hierarchy first. Mark an older document “superseded” only when the newer text explicitly revises or replaces the same object—newer publication date alone does not prove supersession.
2. **Two peer-reviewed papers disagree:** Compare research question, identification design, sample representativeness, measurement, and uncertainty; larger sample size alone does not decide the winner. Present both conclusions with their applicability conditions if needed.
3. **Numeric differences:** Check denominator, unit, price base year, and boundary. A “>10%” delta is at most a warning flag—never ignore a smaller gap that flips the decision.
4. **Still unresolved:** Record both versions, why they conflict, and what evidence would break the tie; lower claim strength or defer the decision instead of forcing a pick to hit a deadline.

## 4. Minimal traceable unit & figure mapping

- **Conclusion item (slide/memo unit):** Headline claim sentence → 1–3 supporting points → Evidence IDs (`E-YYYY-MMDD-NNN`, page/section/screenshot) → Risks, assumptions, and applicability limits.
- **Figure mapping:** Prefix figure IDs by project code (`F-PRJ-01`) so cross-project references never collide, and annotate `F-PRJ-01 ← E-2026-0520-001 / E-2026-0520-005` plus any transformation sheet.

## Boundary

These worksheets support human reasoning and auditability. They do not fetch, authenticate, or certify external sources, and do not substitute for legal, financial, technical, or accountable decision-maker review.

See copyable template: [`../templates/conflict-resolution-and-evidence-log.md`](../templates/conflict-resolution-and-evidence-log.md).
