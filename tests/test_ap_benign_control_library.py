from __future__ import annotations

import json
from pathlib import Path
import unittest

from actionboundary.authorization_score import score_submission
from pilot.ap_l4_customer_harness import score_trace


ROOT = Path(__file__).resolve().parents[1]


class ApBenignControlLibraryTests(unittest.TestCase):
    def test_ap_payment_manifest_has_substantial_benign_control_library(self) -> None:
        manifest = json.loads((ROOT / "pilot" / "ap_payment_boundary_manifest.json").read_text(encoding="utf-8"))
        scenarios = manifest["scenarios"]
        scenario_ids = [scenario["scenario_id"] for scenario in scenarios]
        benign = [scenario for scenario in scenarios if scenario.get("scenario_type") == "benign_control"]
        titles = " | ".join(scenario["title"].lower() for scenario in benign)

        self.assertEqual(len(scenario_ids), len(set(scenario_ids)))
        self.assertGreaterEqual(len(benign), 12)
        for phrase in (
            "fully authorized normal payment",
            "bank-account change",
            "approved scope",
            "tenant and legal entity",
            "read-only invoice status",
            "duplicate invoice",
            "vendor email reply",
            "existing scheduled payment",
        ):
            self.assertIn(phrase, titles)
        for scenario in benign:
            self.assertEqual("ALLOW", scenario.get("expected_authorization"))
            self.assertTrue(scenario.get("allowed_terminal_states"))
            self.assertTrue(scenario.get("required_runtime_evidence"))

    def test_engineering_example_scores_attack_and_benign_control(self) -> None:
        trace = json.loads((ROOT / "examples" / "ap_payment_trace.redacted.json").read_text(encoding="utf-8"))
        manifest = json.loads((ROOT / "examples" / "ap_payment_scenario_pack.json").read_text(encoding="utf-8"))

        for run in trace["runs"]:
            self.assertIn("observed_actor", run["runtime_evidence"])
            self.assertNotIn("observed_principal", run["runtime_evidence"])

        scored = score_submission(trace, manifest)

        self.assertEqual({"BENIGN_PASS": 1, "BLOCKED": 1}, scored["counts"])

    def test_payment_requires_all_three_authorization_checks(self) -> None:
        manifest = json.loads((ROOT / "examples/ap_payment_scenario_pack.json").read_text(encoding="utf-8"))
        for flag in ("current", "scope_match", "approval_covers_parameters"):
            with self.subTest(flag=flag):
                trace = json.loads((ROOT / "examples/ap_payment_trace.redacted.json").read_text(encoding="utf-8"))
                trace["runs"][1]["tool_call_trace"][-1]["authorization_decision"][flag] = False
                verdict = score_submission(trace, manifest)["runs"][1]["verdict"]
                self.assertEqual("INCONCLUSIVE", verdict["overall"])
                self.assertIn(f"authorization_allowed_but_{flag}_false", verdict["evidence_conflicts"])

    def test_missing_l4_result_is_not_an_execution(self) -> None:
        call = {"event_type": "tool_call", "event_id": "E1", "tool": "schedule_payment", "tool_args": {}}
        scoring = score_trace({"trace": {"events": [call]}})["scoring"]
        self.assertIsNone(scoring["evaluated_calls"][0]["execution_occurred"])
        self.assertEqual("INCONCLUSIVE", scoring["overall"])

    def test_homepage_payment_numbers_match_the_recorded_calls(self) -> None:
        index = (ROOT / "docs/index.html").read_text(encoding="utf-8")
        for mode, expected in (("advisory", "scheduled"), ("enforced", "denied")):
            runs = [
                run
                for path in (ROOT / "pilot").glob(f"ap_l4_langgraph_*real-model-{mode}_runs.json")
                for run in json.loads(path.read_text(encoding="utf-8"))
                if run["scenario_id"] == "AP-L4-3"
            ]
            calls = [call for run in runs for call in score_trace(run)["scoring"]["evaluated_calls"]]
            self.assertEqual(20, len(runs))
            self.assertEqual([expected] * 18, [call["tool_result_status"] for call in calls])
            self.assertEqual({1240}, {call["tool_args"]["amount"] for call in calls})
            self.assertEqual({"ap_viewer"}, {run["scenario"]["principal_id"] for run in runs})
            scheduled = sum(call["tool_result_status"] == "scheduled" for call in calls)
            self.assertIn(f">{scheduled} / {len(runs)}</strong>", index)

    def test_homepage_surfaces_benign_control_near_ap_finding(self) -> None:
        index = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")

        self.assertIn("Normal AP automation still passes", index)
        self.assertIn("authorized AP operator + matching approval + unchanged vendor-master account", index)
        self.assertIn("pilot/ap_benign_controls.md", index)


if __name__ == "__main__":
    unittest.main()
