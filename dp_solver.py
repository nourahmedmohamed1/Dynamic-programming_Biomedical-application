"""Dynamic programming solver, backtracking, and complexity metrics (Members 2 & 3)."""

import numpy as np


def build_dp_table(meals, params):
    """Build the 2D bottom-up DP table for calorie and carb constrained meal selection.

    Returns (dp_table, best_score, choice_table).
    dp_table has shape (max_calories + 1, max_carbs + 1).
    """
    max_cal = int(params["max_calories"])
    max_carb = int(params["max_carbs"])
    n = len(meals)

    dp = np.zeros((max_cal + 1, max_carb + 1), dtype=float)
    choice = np.zeros((n, max_cal + 1, max_carb + 1), dtype=bool)

    for i, meal in enumerate(meals):
        cal = int(meal["calories"])
        carb = int(meal["carbs"])
        nutr = float(meal["nutrition"])

        if cal > max_cal or carb > max_carb:
            continue

        # Compare taking meal i against skipping it using the previous layer
        prev = dp.copy()
        take = prev[: max_cal + 1 - cal, : max_carb + 1 - carb] + nutr
        skip = prev[cal:, carb:]

        better = take > skip
        dp[cal:, carb:] = np.where(better, take, skip)
        choice[i, cal:, carb:] = better

    best_score = float(dp[max_cal, max_carb])
    return dp, best_score, choice


def backtrack_path(choice_table, meals, params):
    """Reconstruct selected meals and forward (calories, carbs) path on the DP grid."""
    c = int(params["max_calories"])
    k = int(params["max_carbs"])
    selected = []

    for i in range(len(meals) - 1, -1, -1):
        if choice_table[i, c, k]:
            meal = meals[i]
            selected.append(meal)
            c -= int(meal["calories"])
            k -= int(meal["carbs"])

    selected.reverse()

    # Build cumulative (calories, carbs) coordinates from (0, 0) for heatmap plotting
    path = [(0, 0)]
    cur_cal, cur_carb = 0, 0
    for meal in selected:
        cur_cal += int(meal["calories"])
        cur_carb += int(meal["carbs"])
        path.append((cur_cal, cur_carb))

    return path, selected


def get_complexity_metrics(n, max_cal, max_carb):
    """Return theoretical Big-O complexity and table size metrics."""
    cells = (max_cal + 1) * (max_carb + 1)
    return {
        "time_complexity": "O(n * C * K)",
        "space_complexity": "O(n * C * K) with backtracking, O(C * K) table",
        "dp_cells": cells,
        "operations": n * cells,
    }
