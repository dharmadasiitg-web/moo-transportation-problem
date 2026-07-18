# Multi-Objective Multi-Item Solid Transportation Problem (MOMISTP)

A Python implementation of a **multi-objective, multi-item solid transportation model** —
an optimisation problem that decides how much of each product to ship from
multiple sources to multiple destinations, using multiple modes of
transport ("conveyances"), while simultaneously minimizing **total cost**
and **total delivery time**.

This is a simplified, open-source demonstration of the modelling approach
used in my published research:

> Mardanya, D. et al. (2023). *New Approach to Fuzzy Multi-Objective
> Multi-Item Solid Transportation Problem.* RAIRO – Operations Research
> (Springer / EDP Sciences), IF: 2.526.

📄 Full publication list: see my [Google Scholar profile](https://scholar.google.com/citations?user=tKoK8b8AAAAJ&hl=en)

## Problem overview

A classical transportation problem has two indices — sources and
destinations. A **solid** transportation problem adds a third index,
**conveyance** (e.g. truck, rail, ship), to also decide *how* goods are
shipped. This implementation further extends it to **multiple items**
shipped simultaneously, and handles **two competing objectives** (cost and
time) using the weighted-sum scalarization method.

**Decision variable:**
`x[i, j, k, p]` = quantity of item `p` shipped from source `i` to
destination `j` via conveyance `k`

**Constraints:**
- Total shipped from each source (per item) cannot exceed its supply
- Total received at each destination (per item) must meet its demand
- Total shipped via each conveyance cannot exceed its capacity

**Objectives (minimized):**
1. Total transportation cost
2. Total transportation time

## Repository structure

```
├── transportation_model.py   # Core solver (MOMISTPInstance + MOMISTPSolver classes)
├── example.py                 # Example instance: 2 sources, 2 destinations, 2 conveyances, 2 items
├── plot_pareto_front.py       # Generates the Pareto front plot below
├── pareto_front.png            # Sample output plot
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/<your-username>/moo-transportation-problem.git
cd moo-transportation-problem
pip install -r requirements.txt
```

## Usage

Run the example instance:

```bash
python example.py
```

Sample output:

```
Status        : Optimal
Total Cost    : 640.00
Total Time    : 660.00
Shipments (source -> destination via conveyance, item: qty):
  S1 -> D1 via Rail, Item1: 45.0 units
  S2 -> D2 via Truck, Item1: 55.0 units
  ...
```

Generate the cost-vs-time Pareto front:

```bash
python plot_pareto_front.py
```

![Pareto Front](pareto_front.png)

The plot shows the trade-off curve: as more weight is placed on minimizing
cost, total time increases, and vice versa — allowing a decision-maker to
pick the balance that suits their operational priorities.

## Using your own data

Build a `MOMISTPInstance` with your own sources, destinations, conveyances,
items, supply/demand, capacities, and cost/time matrices (see
`example.py` for the exact format), then:

```python
from transportation_model import MOMISTPSolver

solver = MOMISTPSolver(your_instance)
result = solver.solve(w_cost=0.5, w_time=0.5)
```

## Extending this model

This simplified version uses crisp (deterministic) parameters and the
weighted-sum method for multi-objective optimisation. The published paper
extends this further with:
- **Fuzzy parameters** to handle uncertainty in supply, demand, and costs
- **Machine-learning-assisted optimisation** for large-scale instances
- Alternative multi-objective methods (ε-constraint, goal programming)

## Author

**Dr. Dharmadas Mardanya** — Ph.D. Mathematics (Vidyasagar University),
M.Sc. Mathematics & Computing (IIT Guwahati)

- [LinkedIn](https://www.linkedin.com/in/dr-dharmadas-mardanya-99402456)
- [Google Scholar](https://scholar.google.com/citations?user=tKoK8b8AAAAJ&hl=en)

## License

MIT License — free to use and adapt.
