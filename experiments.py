"""Automated test suite and parameter benchmarking (Member 4)."""

import time

from dp_solver import backtrack_path, build_dp_table
from input_handler import generate_sample_data, validate_inputs


def _brute_force_best(meals, max_cal, max_carb):
    """Exact brute-force reference used to verify small test cases."""
    best = 0.0
    n = len(meals)
    for mask in range(1 << n):
        cal = carb = 0
        nutr = 0.0
        for i in range(n):
            if mask & (1 << i):
                cal += meals[i]["calories"]
                carb += meals[i]["carbs"]
                nutr += meals[i]["nutrition"]
        if cal <= max_cal and carb <= max_carb and nutr > best:
            best = nutr
    return best


def run_test_suite():
    """Run core correctness and edge-case tests."""
    results = []

    # 1. Standard diabetic meal plan vs brute-force optimum
    meals, params = generate_sample_data()
    meals, params = validate_inputs(meals, params)
    _, score, choice = build_dp_table(meals, params)
    _, selected = backtrack_path(choice, meals, params)
    expected = _brute_force_best(meals, params["max_calories"], params["max_carbs"])
    passed = abs(score - expected) < 1e-6 and sum(m["nutrition"] for m in selected) == score
    results.append({"name": "Standard diabetic plan", "score": score, "expected": expected, "passed": passed})

    # 2. Tight carb restriction (must prefer low-carb meals)
    tight_params = {"max_calories": 1000, "max_carbs": 25}
    _, score2, choice2 = build_dp_table(meals, tight_params)
    _, sel2 = backtrack_path(choice2, meals, tight_params)
    expected2 = _brute_force_best(meals, 1000, 25)
    passed2 = (
        abs(score2 - expected2) < 1e-6
        and sum(m["carbs"] for m in sel2) <= 25
        and sum(m["calories"] for m in sel2) <= 1000
    )
    results.append({"name": "Tight carb limit (25g)", "score": score2, "expected": expected2, "passed": passed2})

    # 3. Exact boundary fit
    small_meals = [
        {"name": "Meal A", "calories": 300, "carbs": 30, "nutrition": 50.0},
        {"name": "Meal B", "calories": 200, "carbs": 20, "nutrition": 40.0},
    ]
    exact_params = {"max_calories": 500, "max_carbs": 50}
    _, score3, choice3 = build_dp_table(small_meals, exact_params)
    _, sel3 = backtrack_path(choice3, small_meals, exact_params)
    passed3 = score3 == 90.0 and len(sel3) == 2
    results.append({"name": "Exact boundary fit", "score": score3, "expected": 90.0, "passed": passed3})

    # 4. Edge cases: zero limits + invalid negative input rejection
    _, score4, choice4 = build_dp_table(small_meals, {"max_calories": 0, "max_carbs": 0})
    _, sel4 = backtrack_path(choice4, small_meals, {"max_calories": 0, "max_carbs": 0})
    rejected_invalid = False
    try:
        validate_inputs(small_meals, {"max_calories": -100, "max_carbs": 50})
    except ValueError:
        rejected_invalid = True
    passed4 = score4 == 0.0 and len(sel4) == 0 and rejected_invalid
    results.append({"name": "Edge cases & validation", "score": score4, "expected": 0.0, "passed": passed4})

    return results


def benchmark_parameters(meals=None, cal_limits=None, max_carbs=110):
    """Measure optimal nutrition score and runtime across calorie limits."""
    if meals is None:
        meals, _ = generate_sample_data()
    if cal_limits is None:
        cal_limits = [400, 700, 1000, 1300, 1600]

    records = []
    for cal_limit in cal_limits:
        params = {"max_calories": int(cal_limit), "max_carbs": int(max_carbs)}
        t0 = time.perf_counter()
        _, score, choice = build_dp_table(meals, params)
        _, selected = backtrack_path(choice, meals, params)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

        records.append({
            "max_calories": int(cal_limit),
            "max_carbs": int(max_carbs),
            "score": score,
            "meals_selected": len(selected),
            "runtime_ms": round(elapsed_ms, 2),
        })

    return records


if __name__ == "__main__":
    print("=== Test Suite ===")
    for r in run_test_suite():
        status = "PASS" if r["passed"] else "FAIL"
        print(f"[{status}] {r['name']}: score={r['score']} (expected {r['expected']})")

    print("\n=== Parameter Benchmark ===")
    for row in benchmark_parameters():
        print(
            f"Cal<={row['max_calories']:4d}, Carbs<={row['max_carbs']:3d} -> "
            f"score={row['score']:5.1f}, meals={row['meals_selected']}, time={row['runtime_ms']:.2f} ms"
        )
