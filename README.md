<div align="center">

# 🥗 Diabetic Meal Planner

**Daily meal optimization using 2D Dynamic Programming**

*SBEG 207 — Dynamic Programming in Biomedical Applications*

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/NumPy-2D%20DP-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Matplotlib-Visuals-11557C?style=flat-square" alt="Matplotlib" />
</p>

<img src="figures/dp_heatmap.png" alt="2D DP Heatmap and Optimal Path" width="75%" />

</div>

---

## About the Project

People with diabetes need to stay under two daily limits at the same time: **calories (`C`)** and **carbohydrates (`K`)**, while still getting the best nutrition possible.

This app models meal planning as a **2D 0/1 Knapsack** problem and solves it with bottom-up **Dynamic Programming**. You set your menu and limits, and it finds the exact best combination of meals in milliseconds.

---

## How to Run

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Run the app**
```bash
python main.py
```

**3. Run from the terminal (optional)**
```bash
python main.py --test
```

---

## How the Algorithm Works

The solver builds a **2D table** `DP[c][k]` where each cell stores the highest nutrition score possible within `c` calories and `k` carbs.

- **Base case:** `DP[c][k] = 0` for all `0 ≤ c ≤ C` and `0 ≤ k ≤ K`.
- **Recurrence (reading from `DP_prev`, a copy before meal `i`):**
  ```text
  If c < c_i or k < k_i:
      DP[c][k] = DP_prev[c][k]
  Else:
      DP[c][k] = max(DP_prev[c][k], DP_prev[c - c_i][k - k_i] + v_i)
  ```
- **Backtracking:** A boolean grid `choice[i, c, k]` marks `True` whenever taking meal `i` beats skipping it. Starting from `(C, K)` and walking backward from meal `n - 1` to `0` recovers the exact selected meals.

### Complexity

| Metric | Complexity | Note |
| :--- | :---: | :--- |
| **Time** | `O(n · C · K)` | Backtracking alone takes `O(n)` |
| **Space** | `O(n · C · K)` | `O(C · K)` for the DP score table without backtracking |

---

## Sample Meal Dataset

Default daily limits: **`1200 kcal`** calories · **`110 g`** carbs.

| Meal | Calories (kcal) | Carbs (g) | Nutrition Score |
| :--- | :---: | :---: | :---: |
| Grilled Salmon | 360 | 5 | 92.0 |
| Quinoa Salad | 280 | 38 | 76.0 |
| Greek Yogurt | 150 | 12 | 64.0 |
| Chicken Breast | 310 | 4 | 85.0 |
| Lentil Soup | 230 | 34 | 72.0 |
| Oatmeal & Berries | 290 | 46 | 68.0 |
| Avocado Egg Toast | 340 | 26 | 79.0 |
| Steamed Broccoli | 90 | 14 | 54.0 |

---

## Inside the App

- Start with the built-in 8 diabetic-friendly meals, or add and remove your own.
- Drag the sliders to set your daily **Max Calories** and **Max Carbs**.
- Click **Solve** to see the selected meals, total score, and the 2D DP heatmap with the optimal path.
- Click **Benchmark** to compare scores and runtime across different calorie limits.

---

## Visual Preview

<table>
  <tr>
    <td align="center" width="50%">
      <img src="figures/meal_comparison.png" alt="Selected vs Skipped Meals" width="100%" /><br/>
      <sub><b>Selected (green) vs. Skipped (gray)</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="figures/tight_carb_heatmap.png" alt="Tight Carb Heatmap" width="100%" /><br/>
      <sub><b>Tight Carb Limit (25 g)</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="figures/benchmark_plot.png" alt="Score and Runtime Benchmark" width="85%" /><br/>
      <sub><b>Score &amp; Runtime vs. Calorie Limit</b></sub>
    </td>
  </tr>
</table>

---

## Project Files

```text
├── main.py            # Starts the app
├── gui_app.py         # Tkinter interface and live plots
├── dp_solver.py       # 2D DP table, backtracking & complexity
├── input_handler.py   # Input validation + sample meals
├── experiments.py     # Automated checks & benchmarks
├── visualizer.py      # Heatmaps & comparison charts
├── backtracking.py    # Standalone 1D backtracking reference
├── requirements.txt   # Required Python packages
└── figures/           # Charts shown above
```

---

<div align="center">
  <sub>SBEG 207 · Department of Systems &amp; Biomedical Engineering</sub>
</div>
