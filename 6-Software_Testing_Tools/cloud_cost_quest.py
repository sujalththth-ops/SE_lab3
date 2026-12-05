"""
CloudOps Cost Quest — Interactive FinOps Optimization Challenge Game
Problem Statement #45 | Student: Sujal T H (PES1UG24CS476)

Players inspect multi-cloud resource telemetry across up to 6 optimization rounds,
select the right FinOps remediation action, earn points proportional to monthly
savings and remaining budget rounds, and unlock consecutive streak bonuses
(50% bonus for >= 3 consecutive correct optimizations, 100% bonus for >= 5).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


MAX_ROUNDS = 6


@dataclass(frozen=True)
class CloudScenario:
    resource_id: str
    provider: str
    cpu_pct_14d: float
    attached_disk: bool
    monthly_cost: int


def evaluate_remediation_decision(scenario: CloudScenario, chosen_action: str) -> Dict[str, str]:
    """Validate whether the player's FinOps action matches the cloud asset state."""
    action = chosen_action.strip().upper()
    if action not in {"TERMINATE_IDLE", "DELETE_ORPHAN_DISK", "KEEP_ACTIVE"}:
        raise ValueError(f"Invalid FinOps action: {chosen_action}")

    if not scenario.attached_disk:
        expected = "DELETE_ORPHAN_DISK"
    elif scenario.cpu_pct_14d < 5.0:
        expected = "TERMINATE_IDLE"
    else:
        expected = "KEEP_ACTIVE"

    return {
        "resource_id": scenario.resource_id,
        "expected": expected,
        "chosen": action,
        "result": "OPTIMAL" if action == expected else "SUBOPTIMAL",
    }


def calculate_base_savings_score(monthly_savings: int, remaining_rounds: int) -> int:
    """Calculate base score from monthly dollar savings and efficiency multiplier."""
    if monthly_savings < 0 or remaining_rounds < 0:
        raise ValueError("monthly_savings and remaining_rounds must be non-negative")
    return monthly_savings * 2 + (remaining_rounds * 50)


def check_round_budget_limit(current_round: int, max_rounds: int = MAX_ROUNDS) -> bool:
    """Return True if rounds are still available; False once max rounds are exhausted."""
    if current_round < 0 or max_rounds <= 0:
        raise ValueError("Invalid round boundaries")
    return current_round < max_rounds


def calculate_optimization_streak_bonus(current_streak: int, base_points: int) -> int:
    """Award +50% bonus at streak >= 3 and +100% bonus at streak >= 5."""
    if current_streak < 0 or base_points < 0:
        raise ValueError("current_streak and base_points must be non-negative")
    if current_streak >= 5:
        return base_points
    elif current_streak >= 3:
        return int(base_points * 0.5)
    return 0


def play_demo_session() -> None:
    scenarios: List[CloudScenario] = [
        CloudScenario("ec2-idle-01", "AWS", cpu_pct_14d=1.8, attached_disk=True, monthly_cost=150),
        CloudScenario("az-disk-02", "Azure", cpu_pct_14d=0.0, attached_disk=False, monthly_cost=80),
        CloudScenario("gcp-prod-03", "GCP", cpu_pct_14d=64.0, attached_disk=True, monthly_cost=400),
    ]
    actions = ["TERMINATE_IDLE", "DELETE_ORPHAN_DISK", "KEEP_ACTIVE"]
    streak = 0
    total_score = 0
    for idx, (sc, act) in enumerate(zip(scenarios, actions), start=1):
        if not check_round_budget_limit(idx - 1):
            break
        outcome = evaluate_remediation_decision(sc, act)
        if outcome["result"] == "OPTIMAL":
            streak += 1
            base = calculate_base_savings_score(sc.monthly_cost, MAX_ROUNDS - idx)
            bonus = calculate_optimization_streak_bonus(streak, base)
            total_score += base + bonus
            print(f"Round {idx} [{sc.provider} {sc.resource_id}]: OPTIMAL (+{base} base, +{bonus} streak bonus)")
    print(f"Final CloudOps Cost Quest Score: {total_score}")


if __name__ == "__main__":
    play_demo_session()
