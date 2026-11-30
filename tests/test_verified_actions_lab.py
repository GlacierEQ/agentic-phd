"""Behavioral checks for the verified-action lab and its acknowledgement-only baseline."""

import unittest

from labs.agentic.lab_verified_actions import (
    CASES,
    Note,
    SandboxConnector,
    ack_only,
    readback_and_retry,
    run_case,
)


class VerifiedActionLabTests(unittest.TestCase):
    def test_verified_executor_handles_fault_matrix(self):
        for case in CASES:
            with self.subTest(case=case.name):
                self.assertTrue(run_case(case, readback_and_retry).passed)

    def test_baseline_reveals_false_completions_and_duplicates(self):
        results = {case.name: run_case(case, ack_only) for case in CASES}
        self.assertEqual(
            {name for name, result in results.items() if not result.passed},
            {"timeout_after_commit", "ack_without_effect", "wrong_target", "read_unavailable"},
        )
        self.assertEqual(results["timeout_after_commit"].target_effects, 2)

    def test_request_key_reuses_same_intent_and_rejects_changed_intent(self):
        connector = SandboxConnector()
        original = Note("requested-collection", "Original content")
        connector.add_note(original, "publication")
        connector.add_note(original, "publication")
        for changed in (Note("different-collection", original.body), Note(original.collection, "Revised")):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                connector.add_note(changed, "publication")
        self.assertEqual(connector.read_note("publication"), original)
        self.assertEqual(connector.effects, [("publication", original)])
