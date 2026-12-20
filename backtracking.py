
import random
import time
from itertools import combinations


# ----------------------------------------------------------------------------
# MEMBER 3: backtrack_path
# ----------------------------------------------------------------------------
def backtrack_path(dp_table, foods, cal_limit):
    """Recover the optimal meal from a filled DP table.
    Returns (optimal_path, selected) in forward order.
    Time O(n), extra space O(n)."""
    n = len(foods)
    if len(dp_table) != n + 1 or any(len(row) != cal_limit + 1 for row in dp_table):
        raise ValueError(f"dp_table must be {n + 1} x {cal_limit + 1}")

    k = cal_limit
    path = [(n, k)]
    selected = []

    for i in range(n, 0, -1):
        if dp_table[i][k] != dp_table[i - 1][k]:      # food i was taken
            k -= foods[i - 1]["calories"]
            selected.append(i - 1)
            if k < 0:
                raise ValueError("Inconsistent DP table")
        path.append((i - 1, k))

    return path[::-1], selected[::-1]
