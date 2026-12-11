"""Dynamic programming solver, backtracking, and complexity metrics (Members 2 & 3)."""

def build_dp_table(meals, seq2=None, params=None):
    # stop early if there are no meals or limits given
    if not meals or not params:
        return [], 0

    max_cal = int(params["max_calories"])
    max_carb = int(params["max_carbs"])

    # build the 2d grid with zeros
    dp = []
    for c in range(max_cal + 1):
        row = []
        for k in range(max_carb + 1):
            row.append(0)
        dp.append(row)

    # try every meal
    for meal in meals:
        cal = int(meal["calories"])
        carb = int(meal["carbs"])
        nutr = meal["nutrition"]

        # copy the table so we dont reuse the same meal twice
        new_dp = []
        for row in dp:
            new_row = []
            for val in row:
                new_row.append(val)
            new_dp.append(new_row)

        for c in range(max_cal + 1):
            for k in range(max_carb + 1):
                # check if we have enough calories and carbs for this meal
                if cal <= c and carb <= k:
                    skip = dp[c][k]
                    take = nutr + dp[c - cal][k - carb]

                    if take > skip:
                        new_dp[c][k] = take

        # move to the updated table
        dp = new_dp

    best_score = dp[max_cal][max_carb]
    return dp, best_score

def backtrack_path(
    dp_table: list[list[float]],
    seq1: str,
    seq2: str,
    params: dict,
) -> list[tuple[int, int]]:
    """Trace back the optimal path through the DP table."""
    # TODO (Member 3): Implement traceback from (n, m) to (0, 0)
    pass


def get_complexity_metrics(n: int, m: int) -> dict:
    """Return time and space complexity metrics for sequence lengths n and m."""
    # TODO (Member 3): Return complexity dictionary
    pass
