"""Automated Unit Test Suite (4 Test Cases) for CloudOps Cost Quest."""

import unittest

from cloud_cost_quest import (
    CloudScenario,
    calculate_base_savings_score,
    calculate_optimization_streak_bonus,
    check_round_budget_limit,
    evaluate_remediation_decision,
)


class TestCloudCostQuest(unittest.TestCase):
    def test_case_1_resource_action_validation(self) -> None:
        """Test Case 1: Correct FinOps classification for idle VM, orphan disk, and active VM."""
        idle_vm = CloudScenario("ec2-101", "AWS", cpu_pct_14d=3.2, attached_disk=True, monthly_cost=120)
        orphan_disk = CloudScenario("pd-202", "GCP", cpu_pct_14d=0.0, attached_disk=False, monthly_cost=60)
        active_vm = CloudScenario("vm-303", "Azure", cpu_pct_14d=48.5, attached_disk=True, monthly_cost=250)

        self.assertEqual(evaluate_remediation_decision(idle_vm, "TERMINATE_IDLE")["result"], "OPTIMAL")
        self.assertEqual(evaluate_remediation_decision(orphan_disk, "DELETE_ORPHAN_DISK")["result"], "OPTIMAL")
        self.assertEqual(evaluate_remediation_decision(active_vm, "TERMINATE_IDLE")["result"], "SUBOPTIMAL")

    def test_case_2_savings_score_calculation(self) -> None:
        """Test Case 2: Base savings score calculation with remaining rounds bonus."""
        score = calculate_base_savings_score(monthly_savings=150, remaining_rounds=4)
        self.assertEqual(score, 500)

    def test_case_3_budget_boundary_limit(self) -> None:
        """Test Case 3: Boundary handling when max 6 optimization rounds are exhausted."""
        self.assertTrue(check_round_budget_limit(0))
        self.assertTrue(check_round_budget_limit(5))
        self.assertFalse(check_round_budget_limit(6))

    def test_case_4_optimization_streak_bonus(self) -> None:
        """Test Case 4: Streak bonus multiplier awards 50% bonus at exactly 3 consecutive wins."""
        bonus = calculate_optimization_streak_bonus(current_streak=3, base_points=500)
        self.assertEqual(
            bonus,
            250,
            f"Expected streak bonus of 250 for streak=3, but got {bonus}.",
        )
        self.assertEqual(calculate_optimization_streak_bonus(current_streak=5, base_points=500), 500)


if __name__ == "__main__":
    unittest.main(verbosity=2)
