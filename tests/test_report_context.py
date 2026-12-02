"""Focused tests for declared decision-context rendering."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from r2d.report_context import decision_context_lines


class DecisionContextTests(unittest.TestCase):
    def test_preserves_declared_fields(self):
        fields = {
            "decision_body": "Council sentinel", "deadline": "Date sentinel",
            "default_outcome": "Default sentinel", "why_now": "Timing sentinel",
            "boundaries": "Scope sentinel", "out_of_scope": "Exclusion sentinel",
            "uncertainties": ["Unknown sentinel"],
            "decision_review": {"alternatives": ["Option sentinel"],
                "decision_criteria": ["Criterion sentinel"],
                "affected_stakeholders": ["Stakeholder sentinel"],
                "reversibility": "Fallback sentinel", "key_cost_or_tradeoff": "Cost sentinel",
                "premortem_failure": "Failure sentinel"},
            "artifact": {"form": "Memo sentinel", "owner": "Owner sentinel",
                "readers": ["Reader sentinel"], "channels": ["Distribution sentinel"],
                "survives_author": "Continuity sentinel", "acceptance_criteria": "Acceptance sentinel"},
            "feedback": {"channels": ["Feedback sentinel"], "owner": "Reviewer sentinel",
                "checkin_date": "Check-in sentinel", "review_question": "Question sentinel",
                "next_move_threshold": "Threshold sentinel", "log_filled": False},
        }
        before = deepcopy(fields)
        output = "\n".join(decision_context_lines(fields))
        def check(value):
            if isinstance(value, dict):
                for item in value.values():
                    check(item)
            elif isinstance(value, list):
                for item in value:
                    check(item)
            elif isinstance(value, str):
                self.assertIn(value, output)
        check(fields)
        self.assertEqual(fields, before)

    def test_false_and_true_are_explicit(self):
        for value, expected in ((False, "no"), (True, "yes")):
            with self.subTest(value=value):
                output = "\n".join(decision_context_lines({"feedback": {"log_filled": value}}))
                self.assertIn(f"Feedback log filled (declared): {expected}", output)

    def test_missing_and_blank_values_are_not_invented(self):
        output = "\n".join(decision_context_lines({"why_now": "  ", "uncertainties": []}))
        self.assertIn("Why now: Not declared", output)
        self.assertIn("Default outcome: Not declared", output)
        self.assertIn("### Open uncertainties\n\n- Not declared", output)
        self.assertNotIn("None", output)


if __name__ == "__main__":
    unittest.main()
