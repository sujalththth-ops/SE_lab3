# Software Testing Tools Practice: Vibe Coding Bug Fix & Retest

**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  

---

## 1. Directory Structure

```text
6-Software_Testing_Tools/
├── README.md
├── cloud_cost_quest.py
├── test_cloud_cost_quest.py
├── app_patch.diff
└── vibe_coding_bugfix_guide.md
```

---

## 2. What the Application Does

**CloudOps Cost Quest** (`cloud_cost_quest.py`) is a FinOps-themed interactive optimization challenge where players evaluate AWS, Azure, and GCP resource telemetry across up to 6 rounds, select the optimal remediation action (`TERMINATE_IDLE`, `DELETE_ORPHAN_DISK`, `KEEP_ACTIVE`), earn savings scores, and unlock consecutive streak multipliers (`+50%` at streak `>= 3`, `+100%` at streak `>= 5`).

---

## 3. How to Run Tests

```bash
cd 6-Software_Testing_Tools
python test_cloud_cost_quest.py
```

---

## 4. Test Results Comparison Table

| Test Case | Method Name | Before Patch | After Patch |
| :--- | :--- | :---: | :---: |
| **Test 1** | `test_case_1_resource_action_validation` | **PASS** | **PASS** |
| **Test 2** | `test_case_2_savings_score_calculation` | **PASS** | **PASS** |
| **Test 3** | `test_case_3_budget_boundary_limit` | **PASS** | **PASS** |
| **Test 4** | `test_case_4_optimization_streak_bonus` | **FAIL** (`0 != 250`) | **PASS** |

- **Bug Found:** Off-by-one comparison (`current_streak > 3` instead of `current_streak >= 3`) dropped the 50% streak bonus at 3 consecutive wins.
- **Patch Applied:** [`app_patch.diff`](./app_patch.diff) updated operator to `>= 3`.
