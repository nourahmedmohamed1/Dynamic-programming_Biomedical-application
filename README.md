# SBEG 207 — Dynamic Programming in Biomedical Applications

**Biomedical Problem:** Diabetic Daily Meal Nutrition Optimization (2D 0/1 Knapsack).  
Given a list of meals with calorie, carbohydrate, and clinical nutrition values, the solver finds the subset of meals that maximizes total nutrition score without exceeding daily calorie (`C`) and carbohydrate (`K`) limits.

## Project Structure

- `input_handler.py` — Input validation and sample meal dataset (Member 1)
- `dp_solver.py` — Bottom-up 2D DP table, backtracking, and Big-O metrics (Members 2 & 3)
- `experiments.py` — Automated test suite and parameter benchmarking (Member 4)
- `visualizer.py` — DP heatmap with optimal path and comparison charts (Member 5)
- `gui_app.py` — Minimal Tkinter GUI integrating all modules (Member 6)
- `main.py` — Application entry point (Member 6)

## Setup & Execution

```bash
pip install -r requirements.txt
python main.py
```

To run the automated test suite and benchmarks from the command line:

```bash
python main.py --test
```
