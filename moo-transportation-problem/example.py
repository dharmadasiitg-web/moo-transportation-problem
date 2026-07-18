"""
Example: a small multi-item solid transportation instance with
2 sources, 2 destinations, 2 conveyances, and 2 items.

Run:
    python example.py
"""

from transportation_model import MOMISTPInstance, MOMISTPSolver


def build_example_instance() -> MOMISTPInstance:
    sources = ["S1", "S2"]
    destinations = ["D1", "D2"]
    conveyances = ["Truck", "Rail"]
    items = ["Item1", "Item2"]

    supply = {
        ("S1", "Item1"): 50, ("S1", "Item2"): 40,
        ("S2", "Item1"): 60, ("S2", "Item2"): 50,
    }
    demand = {
        ("D1", "Item1"): 45, ("D1", "Item2"): 35,
        ("D2", "Item1"): 55, ("D2", "Item2"): 45,
    }
    conveyance_capacity = {"Truck": 120, "Rail": 150}

    # Unit cost[i,j,k,p] and unit time[i,j,k,p]
    cost = {
        ("S1", "D1", "Truck", "Item1"): 4, ("S1", "D1", "Rail", "Item1"): 3,
        ("S1", "D2", "Truck", "Item1"): 6, ("S1", "D2", "Rail", "Item1"): 5,
        ("S2", "D1", "Truck", "Item1"): 5, ("S2", "D1", "Rail", "Item1"): 4,
        ("S2", "D2", "Truck", "Item1"): 3, ("S2", "D2", "Rail", "Item1"): 2,

        ("S1", "D1", "Truck", "Item2"): 5, ("S1", "D1", "Rail", "Item2"): 4,
        ("S1", "D2", "Truck", "Item2"): 7, ("S1", "D2", "Rail", "Item2"): 6,
        ("S2", "D1", "Truck", "Item2"): 6, ("S2", "D1", "Rail", "Item2"): 5,
        ("S2", "D2", "Truck", "Item2"): 4, ("S2", "D2", "Rail", "Item2"): 3,
    }
    time = {
        ("S1", "D1", "Truck", "Item1"): 3, ("S1", "D1", "Rail", "Item1"): 5,
        ("S1", "D2", "Truck", "Item1"): 4, ("S1", "D2", "Rail", "Item1"): 6,
        ("S2", "D1", "Truck", "Item1"): 2, ("S2", "D1", "Rail", "Item1"): 4,
        ("S2", "D2", "Truck", "Item1"): 3, ("S2", "D2", "Rail", "Item1"): 5,

        ("S1", "D1", "Truck", "Item2"): 3, ("S1", "D1", "Rail", "Item2"): 5,
        ("S1", "D2", "Truck", "Item2"): 4, ("S1", "D2", "Rail", "Item2"): 6,
        ("S2", "D1", "Truck", "Item2"): 2, ("S2", "D1", "Rail", "Item2"): 4,
        ("S2", "D2", "Truck", "Item2"): 3, ("S2", "D2", "Rail", "Item2"): 5,
    }

    return MOMISTPInstance(
        sources=sources, destinations=destinations,
        conveyances=conveyances, items=items,
        supply=supply, demand=demand,
        conveyance_capacity=conveyance_capacity,
        cost=cost, time=time,
    )


def main():
    instance = build_example_instance()
    solver = MOMISTPSolver(instance)

    print("=" * 60)
    print("SINGLE SOLVE (equal weights: 0.5 cost / 0.5 time)")
    print("=" * 60)
    result = solver.solve(w_cost=0.5, w_time=0.5)
    print(f"Status        : {result['status']}")
    print(f"Total Cost    : {result['total_cost']:.2f}")
    print(f"Total Time    : {result['total_time']:.2f}")
    print("Shipments (source -> destination via conveyance, item: qty):")
    for (i, j, k, p), qty in result["shipments"].items():
        print(f"  {i} -> {j} via {k}, {p}: {qty:.1f} units")

    print()
    print("=" * 60)
    print("PARETO FRONT (trade-off between cost and time)")
    print("=" * 60)
    front = solver.pareto_front(n_points=6)
    print(f"{'w_cost':>8} | {'Total Cost':>12} | {'Total Time':>12}")
    print("-" * 38)
    for w_cost, total_cost, total_time in front:
        print(f"{w_cost:>8} | {total_cost:>12.2f} | {total_time:>12.2f}")


if __name__ == "__main__":
    main()
