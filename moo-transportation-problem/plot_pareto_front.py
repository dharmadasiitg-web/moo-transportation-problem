"""
Generates a Pareto front plot (cost vs. time trade-off) and saves it
as pareto_front.png for use in the README.

Run:
    python plot_pareto_front.py
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from transportation_model import MOMISTPSolver
from example import build_example_instance


def main():
    instance = build_example_instance()
    solver = MOMISTPSolver(instance)
    front = solver.pareto_front(n_points=10)

    costs = [f[1] for f in front]
    times = [f[2] for f in front]

    plt.figure(figsize=(6, 4.5))
    plt.plot(costs, times, marker="o", color="#1F3864", linewidth=2)
    plt.xlabel("Total Transportation Cost")
    plt.ylabel("Total Transportation Time")
    plt.title("Pareto Front: Cost vs. Time Trade-off")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("pareto_front.png", dpi=150)
    print("Saved pareto_front.png")


if __name__ == "__main__":
    main()
