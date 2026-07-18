"""
Multi-Objective Multi-Item Solid Transportation Problem (MOMISTP)
===================================================================

A "solid" transportation problem extends the classical transportation
problem with a third index — conveyances (e.g. truck, rail, ship) — in
addition to the usual sources and destinations. This module solves a
multi-item, multi-objective version using the weighted-sum scalarization
method, implemented with PuLP (open-source MILP solver interface).

Two objectives are modelled (both minimized):
    1. Total transportation cost
    2. Total transportation time (as a proxy cost, e.g. average lead time)

Decision variable:
    x[i, j, k, p] = quantity of item p shipped from source i to
                    destination j via conveyance k

Constraints:
    - Supply availability at each source (per item)
    - Demand satisfaction at each destination (per item)
    - Conveyance capacity limits

This is a simplified, teaching-oriented implementation of the modelling
approach described in:
    Mardanya, D. et al. (2023). "New Approach to Fuzzy Multi-Objective
    Multi-Item Solid Transportation Problem." RAIRO - Operations Research.

Author: Dr. Dharmadas Mardanya
"""

from dataclasses import dataclass, field
from typing import Dict, Tuple, List
import pulp


@dataclass
class MOMISTPInstance:
    """Container for a problem instance."""
    sources: List[str]
    destinations: List[str]
    conveyances: List[str]
    items: List[str]

    supply: Dict[Tuple[str, str], float]        # (source, item) -> quantity
    demand: Dict[Tuple[str, str], float]        # (destination, item) -> quantity
    conveyance_capacity: Dict[str, float]        # conveyance -> total capacity

    cost: Dict[Tuple[str, str, str, str], float]   # (i, j, k, p) -> unit cost
    time: Dict[Tuple[str, str, str, str], float]   # (i, j, k, p) -> unit time


class MOMISTPSolver:
    """Weighted-sum solver for the multi-objective solid transportation problem."""

    def __init__(self, instance: MOMISTPInstance):
        self.inst = instance

    def solve(self, w_cost: float = 0.5, w_time: float = 0.5, verbose: bool = False):
        """
        Solve the weighted-sum scalarized problem:
            minimize  w_cost * TotalCost + w_time * TotalTime

        Weights should sum to 1 but the method is tolerant if they don't
        (they are simply used as relative weights).
        """
        inst = self.inst
        prob = pulp.LpProblem("MOMISTP", pulp.LpMinimize)

        # Decision variables: x[i,j,k,p] >= 0
        x = {}
        for i in inst.sources:
            for j in inst.destinations:
                for k in inst.conveyances:
                    for p in inst.items:
                        x[i, j, k, p] = pulp.LpVariable(
                            f"x_{i}_{j}_{k}_{p}", lowBound=0, cat="Continuous"
                        )

        # Objective: weighted sum of total cost and total time
        total_cost = pulp.lpSum(
            inst.cost.get((i, j, k, p), 0) * x[i, j, k, p]
            for i in inst.sources for j in inst.destinations
            for k in inst.conveyances for p in inst.items
        )
        total_time = pulp.lpSum(
            inst.time.get((i, j, k, p), 0) * x[i, j, k, p]
            for i in inst.sources for j in inst.destinations
            for k in inst.conveyances for p in inst.items
        )
        prob += w_cost * total_cost + w_time * total_time

        # Supply constraints: total shipped from source i for item p <= supply
        for i in inst.sources:
            for p in inst.items:
                prob += (
                    pulp.lpSum(x[i, j, k, p] for j in inst.destinations for k in inst.conveyances)
                    <= inst.supply.get((i, p), 0),
                    f"Supply_{i}_{p}",
                )

        # Demand constraints: total received at destination j for item p >= demand
        for j in inst.destinations:
            for p in inst.items:
                prob += (
                    pulp.lpSum(x[i, j, k, p] for i in inst.sources for k in inst.conveyances)
                    >= inst.demand.get((j, p), 0),
                    f"Demand_{j}_{p}",
                )

        # Conveyance capacity constraints (aggregated across items)
        for k in inst.conveyances:
            prob += (
                pulp.lpSum(
                    x[i, j, k, p] for i in inst.sources for j in inst.destinations for p in inst.items
                )
                <= inst.conveyance_capacity.get(k, 0),
                f"Capacity_{k}",
            )

        solver = pulp.PULP_CBC_CMD(msg=verbose)
        prob.solve(solver)

        solution = {
            key: var.value() for key, var in x.items() if var.value() and var.value() > 1e-6
        }
        result = {
            "status": pulp.LpStatus[prob.status],
            "total_cost": pulp.value(total_cost),
            "total_time": pulp.value(total_time),
            "objective": pulp.value(prob.objective),
            "shipments": solution,
        }
        return result

    def pareto_front(self, n_points: int = 6, verbose: bool = False):
        """
        Trace an approximate Pareto front by sweeping the weighted-sum
        parameter w_cost from 0 to 1 (w_time = 1 - w_cost).
        Returns a list of (w_cost, total_cost, total_time) tuples.
        """
        front = []
        for i in range(n_points):
            w_cost = i / (n_points - 1)
            w_time = 1 - w_cost
            res = self.solve(w_cost=w_cost, w_time=w_time, verbose=verbose)
            front.append((round(w_cost, 2), res["total_cost"], res["total_time"]))
        return front
