# Vibe Coding Bug Fix Guide & Retesting Report

**Course:** Software Engineering Lab (UE24CS252AA) — Individual Project Assignment  
**Student:** Sujal T H | **SRN:** PES1UG24CS476  
**Problem Statement #45:** Multi-Cloud Asset Cost Optimization Portal  
**Folder:** `6-Software_Testing_Tools`  

---

## 1. Overview of the Vibe Coding Workflow

1. **Run Initial Test Suite:** Execute all 4 automated unit tests against the unpatched `cloud_cost_quest.py`.
2. **Isolate the Failing Test:** Capture the exact assertion failure and stack trace.
3. **Prompt AI Coding Assistant:** Provide the failing assertion and `calculate_optimization_streak_bonus()` implementation to diagnose the logic defect.
4. **Apply Minimal Patch:** Review and apply the unified diff (`app_patch.diff`).
5. **Retest & Verify:** Re-run `python test_cloud_cost_quest.py` to confirm 4/4 tests pass with zero regressions.

---

## 2. Step 1: Initial Baseline Test Run (Before Fix)

With the off-by-one condition `elif current_streak > 3:`, running `python test_cloud_cost_quest.py` produced:

```text
test_case_1_resource_action_validation ... ok
test_case_2_savings_score_calculation ... ok
test_case_3_budget_boundary_limit ... ok
test_case_4_optimization_streak_bonus ... FAIL

======================================================================
FAIL: test_case_4_optimization_streak_bonus
----------------------------------------------------------------------
AssertionError: 0 != 250 : Expected streak bonus of 250 for streak=3, but got 0.
----------------------------------------------------------------------
Ran 4 tests in 0.001s

FAILED (failures=1)
```

---

## 3. Step 2: AI Diagnosis Prompt & Minimal Patch

> **Prompt:**  
> *"In `calculate_optimization_streak_bonus(current_streak, base_points)`, `test_case_4_optimization_streak_bonus` fails with `AssertionError: 0 != 250 : Expected streak bonus of 250 for streak=3, but got 0`. Diagnose the boundary bug and produce a minimal unified diff."*

### Root Cause
`elif current_streak > 3:` used strict inequality (`>`), skipping `current_streak == 3` and returning `0` instead of `int(base_points * 0.5)`.

### Patch Applied (`app_patch.diff`)
```diff
--- cloud_cost_quest.py.orig
+++ cloud_cost_quest.py
@@ -54,7 +54,7 @@
     if current_streak >= 5:
         return base_points
-    elif current_streak > 3:
+    elif current_streak >= 3:
         return int(base_points * 0.5)
     return 0
```

---

## 4. Step 3: Retesting (After Fix)

```text
test_case_1_resource_action_validation (__main__.TestCloudCostQuest.test_case_1_resource_action_validation)
Test Case 1: Correct FinOps classification for idle VM, orphan disk, and active VM. ... ok
test_case_2_savings_score_calculation (__main__.TestCloudCostQuest.test_case_2_savings_score_calculation)
Test Case 2: Base savings score calculation with remaining rounds bonus. ... ok
test_case_3_budget_boundary_limit (__main__.TestCloudCostQuest.test_case_3_budget_boundary_limit)
Test Case 3: Boundary handling when max 6 optimization rounds are exhausted. ... ok
test_case_4_optimization_streak_bonus (__main__.TestCloudCostQuest.test_case_4_optimization_streak_bonus)
Test Case 4: Streak bonus multiplier awards 50% bonus at exactly 3 consecutive wins. ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

**Final Outcome:** 4 out of 4 unit tests passing (100% green).
