"""Main entry point for SBEG 207 project (Member 6)."""

import sys

from experiments import benchmark_parameters, run_test_suite
from gui_app import launch_gui


def main():
    if "--test" in sys.argv:
        for r in run_test_suite():
            status = "PASS" if r["passed"] else "FAIL"
            print(f"[{status}] {r['name']}: score={r['score']} (expected {r['expected']})")
        print()
        for row in benchmark_parameters():
            print(
                f"Cal<={row['max_calories']:4d}, Carbs<={row['max_carbs']:3d} -> "
                f"score={row['score']:5.1f}, meals={row['meals_selected']}, time={row['runtime_ms']:.2f} ms"
            )
    else:
        launch_gui()


if __name__ == "__main__":
    main()
