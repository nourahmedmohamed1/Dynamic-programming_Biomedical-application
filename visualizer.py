"""Visualization utilities for DP heatmaps and benchmark plots (Member 5)."""

import matplotlib.pyplot as plt


def draw_dp_heatmap(dp_table, optimal_path, selected_meals=None, ax=None, save_path=None):
    """Render the 2D DP table as a heatmap with the optimal path overlaid."""
    standalone = ax is None
    if standalone:
        fig, ax = plt.subplots(figsize=(7, 5))
    else:
        fig = ax.figure

    im = ax.imshow(
        dp_table,
        origin="lower",
        aspect="auto",
        cmap="YlGnBu",
        interpolation="nearest",
    )
    fig.colorbar(im, ax=ax, label="Nutrition Score")

    if optimal_path:
        cals = [pt[0] for pt in optimal_path]
        carbs = [pt[1] for pt in optimal_path]
        ax.plot(carbs, cals, color="#d62728", linewidth=2.0, marker="o", markersize=5, label="Optimal Path")

        end_cal, end_carb = optimal_path[-1]
        best_val = dp_table[end_cal, end_carb]
        # Keep the callout inside the axes when the optimum is near an edge
        dx = -115 if end_carb > dp_table.shape[1] * 0.6 else 10
        dy = 12 if end_cal < dp_table.shape[0] * 0.2 else -22
        ax.annotate(
            f"Optimal: {best_val:.1f}\n({end_cal} kcal, {end_carb}g)",
            xy=(end_carb, end_cal),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=8,
            color="#222222",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#d62728", alpha=0.92),
        )
        ax.legend(loc="lower right", frameon=True, fontsize=8)

    ax.set_title("DP Nutrition Table & Optimal Path", fontsize=11)
    ax.set_xlabel("Carbohydrates (g)")
    ax.set_ylabel("Calories (kcal)")

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    if standalone and not save_path:
        plt.tight_layout()
        plt.show()


def plot_comparisons(experiment_results, fig=None, save_path=None):
    """Plot optimal score and runtime across calorie limits."""
    standalone = fig is None
    if standalone:
        fig = plt.figure(figsize=(8, 4.5))

    fig.clear()
    cals = [r["max_calories"] for r in experiment_results]
    scores = [r["score"] for r in experiment_results]
    times = [r["runtime_ms"] for r in experiment_results]

    ax1 = fig.add_subplot(1, 2, 1)
    ax1.plot(cals, scores, marker="o", color="#1f77b4", linewidth=2)
    ax1.set_title("Nutrition Score vs Calorie Limit", fontsize=10)
    ax1.set_xlabel("Max Calories (kcal)")
    ax1.set_ylabel("Optimal Score")
    ax1.grid(True, linestyle="--", alpha=0.4)

    ax2 = fig.add_subplot(1, 2, 2)
    ax2.bar([str(c) for c in cals], times, color="#2ca02c", alpha=0.8)
    ax2.set_title("Runtime vs Calorie Limit", fontsize=10)
    ax2.set_xlabel("Max Calories (kcal)")
    ax2.set_ylabel("Time (ms)")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.4)

    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.14, top=0.90, wspace=0.32)

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    if standalone and not save_path:
        plt.show()
