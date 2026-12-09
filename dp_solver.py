"""Dynamic programming solver, backtracking, and complexity metrics (Members 2 & 3)."""


def build_dp_table(seq1: str, seq2: str, params: dict) -> tuple[list[list[float]], float]:
    """Build the DP score table and return (dp_table, optimal_score)."""
    # TODO (Member 2): Implement DP table initialization and recurrence
    pass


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
