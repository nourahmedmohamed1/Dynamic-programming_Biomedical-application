"""Minimal Tkinter GUI for Diabetic Meal Nutrition Optimization (Member 6)."""

import tkinter as tk
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from dp_solver import backtrack_path, build_dp_table, get_complexity_metrics
from experiments import benchmark_parameters
from input_handler import generate_sample_data, validate_inputs, validate_single_meal
from visualizer import draw_dp_heatmap, plot_comparisons


class MealPlannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Diabetic Meal Planner")
        self.root.geometry("1140x680")
        self.root.minsize(960, 600)

        self.meals = []
        self.max_cal_var = tk.IntVar(value=1200)
        self.max_carb_var = tk.IntVar(value=110)

        self._build_layout()
        self.load_sample()

    def _build_layout(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill=tk.BOTH, expand=True)

        # Left panel: inputs, sliders, actions, and result summary
        left = ttk.Frame(main, width=390)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left.pack_propagate(False)

        # Meal table
        cols = ("name", "cal", "carb", "nutr")
        self.tree = ttk.Treeview(left, columns=cols, show="headings", height=8)
        self.tree.heading("name", text="Meal")
        self.tree.heading("cal", text="Cal")
        self.tree.heading("carb", text="Carbs")
        self.tree.heading("nutr", text="Score")
        self.tree.column("name", width=180, anchor=tk.W)
        self.tree.column("cal", width=60, anchor=tk.CENTER)
        self.tree.column("carb", width=60, anchor=tk.CENTER)
        self.tree.column("nutr", width=60, anchor=tk.CENTER)
        self.tree.pack(fill=tk.X)

        # Add meal inline row
        add_row = ttk.Frame(left, padding=(0, 6, 0, 4))
        add_row.pack(fill=tk.X)

        self.name_entry = ttk.Entry(add_row, width=18)
        self.cal_entry = ttk.Entry(add_row, width=6)
        self.carb_entry = ttk.Entry(add_row, width=6)
        self.nutr_entry = ttk.Entry(add_row, width=6)

        ttk.Label(add_row, text="Name").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(add_row, text="Cal").grid(row=0, column=1)
        ttk.Label(add_row, text="Carbs").grid(row=0, column=2)
        ttk.Label(add_row, text="Score").grid(row=0, column=3)

        self.name_entry.grid(row=1, column=0, padx=(0, 4))
        self.cal_entry.grid(row=1, column=1, padx=2)
        self.carb_entry.grid(row=1, column=2, padx=2)
        self.nutr_entry.grid(row=1, column=3, padx=2)
        ttk.Button(add_row, text="Add", width=6, command=self.add_meal).grid(row=1, column=4, padx=(4, 0))

        # Meal list buttons
        list_btns = ttk.Frame(left, padding=(0, 2, 0, 8))
        list_btns.pack(fill=tk.X)
        ttk.Button(list_btns, text="Remove Selected", command=self.remove_meal).pack(side=tk.LEFT)
        ttk.Button(list_btns, text="Load Sample", command=self.load_sample).pack(side=tk.RIGHT)

        # Constraint sliders
        cal_header = ttk.Frame(left)
        cal_header.pack(fill=tk.X, pady=(4, 0))
        ttk.Label(cal_header, text="Max Calories (kcal)").pack(side=tk.LEFT)
        self.cal_val_lbl = ttk.Label(cal_header, text="1200")
        self.cal_val_lbl.pack(side=tk.RIGHT)

        ttk.Scale(
            left,
            from_=0,
            to=2500,
            variable=self.max_cal_var,
            command=lambda v: self.cal_val_lbl.config(text=str(int(float(v)))),
        ).pack(fill=tk.X, pady=(0, 6))

        carb_header = ttk.Frame(left)
        carb_header.pack(fill=tk.X)
        ttk.Label(carb_header, text="Max Carbs (g)").pack(side=tk.LEFT)
        self.carb_val_lbl = ttk.Label(carb_header, text="110")
        self.carb_val_lbl.pack(side=tk.RIGHT)

        ttk.Scale(
            left,
            from_=0,
            to=300,
            variable=self.max_carb_var,
            command=lambda v: self.carb_val_lbl.config(text=str(int(float(v)))),
        ).pack(fill=tk.X, pady=(0, 10))

        # Primary action buttons
        action_row = ttk.Frame(left)
        action_row.pack(fill=tk.X, pady=(0, 10))
        ttk.Button(action_row, text="Solve", command=self.solve).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 4))
        ttk.Button(action_row, text="Benchmark", command=self.run_benchmark).pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(4, 0))

        # Result summary box with vertical scrollbar
        result_frame = ttk.Frame(left)
        result_frame.pack(fill=tk.BOTH, expand=True)

        scroll = ttk.Scrollbar(result_frame, orient=tk.VERTICAL)
        self.result_text = tk.Text(
            result_frame,
            wrap=tk.WORD,
            font=("TkDefaultFont", 9),
            state=tk.DISABLED,
            relief=tk.SOLID,
            borderwidth=1,
            padx=6,
            pady=6,
            yscrollcommand=scroll.set,
        )
        scroll.config(command=self.result_text.yview)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Right panel: matplotlib visualization canvas
        right = ttk.Frame(main)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(6.8, 5.8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=right)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def _refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for i, m in enumerate(self.meals):
            self.tree.insert("", tk.END, iid=str(i), values=(m["name"], m["calories"], m["carbs"], f"{m['nutrition']:.1f}"))

    def _set_result(self, text):
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, text)
        self.result_text.config(state=tk.DISABLED)

    def add_meal(self):
        try:
            meal = validate_single_meal(
                self.name_entry.get(),
                self.cal_entry.get(),
                self.carb_entry.get(),
                self.nutr_entry.get(),
            )
        except ValueError as err:
            messagebox.showerror("Invalid Meal", str(err))
            return

        self.meals.append(meal)
        self._refresh_table()
        for entry in (self.name_entry, self.cal_entry, self.carb_entry, self.nutr_entry):
            entry.delete(0, tk.END)

    def remove_meal(self):
        selected = self.tree.selection()
        if not selected:
            return
        idx = int(selected[0])
        self.meals.pop(idx)
        self._refresh_table()

    def load_sample(self):
        self.meals, params = generate_sample_data()
        self.max_cal_var.set(params["max_calories"])
        self.max_carb_var.set(params["max_carbs"])
        self.cal_val_lbl.config(text=str(params["max_calories"]))
        self.carb_val_lbl.config(text=str(params["max_carbs"]))
        self._refresh_table()
        self.solve()

    def solve(self):
        params = {
            "max_calories": int(self.max_cal_var.get()),
            "max_carbs": int(self.max_carb_var.get()),
        }
        try:
            meals, params = validate_inputs(self.meals, params)
        except ValueError as err:
            messagebox.showerror("Input Error", str(err))
            return

        dp_table, best_score, choice_table = build_dp_table(meals, params)
        path, selected = backtrack_path(choice_table, meals, params)
        metrics = get_complexity_metrics(len(meals), params["max_calories"], params["max_carbs"])

        total_cal = sum(m["calories"] for m in selected)
        total_carb = sum(m["carbs"] for m in selected)
        meal_lines = "\n".join(
            f" - {m['name']} ({m['calories']} kcal, {m['carbs']}g, {m['nutrition']:.1f})"
            for m in selected
        ) or " - None (limits too low)"

        summary = (
            f"Optimal Score: {best_score:.1f}\n"
            f"Used: {total_cal}/{params['max_calories']} kcal | "
            f"{total_carb}/{params['max_carbs']}g carbs\n"
            f"Complexity: {metrics['time_complexity']} ({metrics['dp_cells']:,} cells)\n\n"
            f"Selected Meals:\n{meal_lines}"
        )
        self._set_result(summary)

        self.fig.clear()
        ax = self.fig.add_subplot(1, 1, 1)
        draw_dp_heatmap(dp_table, path, selected_meals=selected, ax=ax)
        self.fig.tight_layout(pad=1.4)
        self.canvas.draw()

    def run_benchmark(self):
        params = {
            "max_calories": int(self.max_cal_var.get()),
            "max_carbs": int(self.max_carb_var.get()),
        }
        try:
            meals, params = validate_inputs(self.meals, params)
        except ValueError as err:
            messagebox.showerror("Input Error", str(err))
            return

        results = benchmark_parameters(meals=meals, max_carbs=params["max_carbs"])
        plot_comparisons(results, fig=self.fig)
        self.canvas.draw()

        lines = [f"Benchmark (max carbs = {params['max_carbs']}g):"]
        for r in results:
            lines.append(
                f" - {r['max_calories']} kcal: score {r['score']:.1f} "
                f"({r['meals_selected']} meals, {r['runtime_ms']:.1f} ms)"
            )
        self._set_result("\n".join(lines))


def launch_gui():
    """Launch the Tkinter GUI."""
    root = tk.Tk()
    MealPlannerApp(root)
    root.mainloop()
