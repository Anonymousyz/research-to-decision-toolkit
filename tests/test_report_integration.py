"""Verify context is included by the public Markdown renderer."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from r2d.scoring import render_markdown


class ReportIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.report = {"decision": "Structural verdict", "total": 18, "max": 24,
            "normalized_pct": 75.0, "veto": False, "areas": [],
            "veto_items": [], "top_gaps": [], "method_boundary": "Boundary sentinel"}

    def test_includes_context_without_mutating_inputs(self):
        doc = {"decision": "Decision sentinel", "claims": [],
            "decision_body": "Council sentinel", "uncertainties": ["Unknown sentinel"],
            "artifact": {"acceptance_criteria": "Acceptance sentinel"},
            "feedback": {"log_filled": False}}
        before = deepcopy((doc, self.report))
        output = render_markdown(doc, self.report)
        for text in ("Council sentinel", "Unknown sentinel", "Acceptance sentinel",
                     "Feedback log filled (declared): no", "18/24 (75.0%)",
                     "Boundary sentinel", "This output is not approval"):
            self.assertIn(text, output)
        self.assertEqual((doc, self.report), before)
        for heading in ("Decision context", "Alternatives and trade-offs", "Uncertainties",
                        "Artifact and acceptance", "Feedback and reconsideration"):
            self.assertEqual(output.count("## " + heading + "\n"), 1)

    def test_missing_optional_context_is_explicit(self):
        output = render_markdown({"decision": "Minimal", "claims": []}, self.report)
        self.assertIn("Why now: Not declared", output)
        self.assertIn("Boundaries: Not declared", output)
        self.assertIn("Out of scope: Not declared", output)


if __name__ == "__main__":
    unittest.main()
