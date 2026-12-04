"""Complexity theory and game theory: DPLL SAT, DP subset sum, pure/mixed Nash, Shapley."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from itertools import permutations


def subset_sum_dp(nums: Sequence[int], target: int) -> bool:
    """Exact pseudo-polynomial dynamic programming solver for non-negative Subset Sum."""
    if target < 0 or any(x < 0 for x in nums):
        raise ValueError("nums and target must be non-negative integers")
    reachable = {0}
    for num in nums:
        reachable |= {s + num for s in reachable if s + num <= target}
        if target in reachable:
            return True
    return target in reachable


def _simplify_cnf(
    clauses: list[list[int]],
    literal: int,
) -> list[list[int]] | None:
    reduced: list[list[int]] = []
    for clause in clauses:
        if literal in clause:
            continue
        new_clause = [lit for lit in clause if lit != -literal]
        if not new_clause:
            return None
        reduced.append(new_clause)
    return reduced


def _dpll_search(
    clauses: list[list[int]],
    assignment: dict[int, bool],
) -> dict[int, bool] | None:
    work = clauses
    assign = dict(assignment)
    while True:
        unit = next((c[0] for c in work if len(c) == 1), None)
        if unit is None:
            break
        assign[abs(unit)] = unit > 0
        next_work = _simplify_cnf(work, unit)
        if next_work is None:
            return None
        work = next_work
    if not work:
        return assign

    lit_set = {lit for c in work for lit in c}
    for lit in list(lit_set):
        if -lit not in lit_set:
            assign[abs(lit)] = lit > 0
            next_work = _simplify_cnf(work, lit)
            if next_work is None:
                return None
            return _dpll_search(next_work, assign)

    branch_lit = work[0][0]
    for chosen in (branch_lit, -branch_lit):
        next_work = _simplify_cnf(work, chosen)
        if next_work is not None:
            next_assign = dict(assign)
            next_assign[abs(chosen)] = chosen > 0
            result = _dpll_search(next_work, next_assign)
            if result is not None:
                return result
    return None


def solve_sat_dpll(cnf: Sequence[Sequence[int]]) -> dict[int, bool] | None:
    """Exact DPLL SAT solver with unit propagation and pure-literal elimination."""
    clauses = [list(c) for c in cnf]
    if any(len(c) == 0 for c in clauses):
        return None
    variables = {abs(lit) for c in clauses for lit in c}
    model = _dpll_search(clauses, {})
    if model is None:
        return None
    for var in variables:
        model.setdefault(var, False)
    return model


def nash_equilibrium_2x2(
    payoff_a: Sequence[Sequence[float]],
    payoff_b: Sequence[Sequence[float]],
    tol: float = 1e-12,
) -> list[tuple[int, int]]:
    """All pure-strategy Nash equilibria of a 2x2 bimatrix game (handles ties exactly)."""
    equilibria: list[tuple[int, int]] = []
    for i in range(2):
        for j in range(2):
            max_a = max(payoff_a[0][j], payoff_a[1][j])
            max_b = max(payoff_b[i][0], payoff_b[i][1])
            if payoff_a[i][j] >= max_a - tol and payoff_b[i][j] >= max_b - tol:
                equilibria.append((i, j))
    return equilibria


def mixed_nash_2x2(
    payoff_a: Sequence[Sequence[float]],
    payoff_b: Sequence[Sequence[float]],
) -> tuple[tuple[float, float], tuple[float, float]]:
    """Completely mixed Nash equilibrium ((p, 1-p), (q, 1-q)) for a non-degenerate 2x2 game."""
    a00, a01 = payoff_a[0][0], payoff_a[0][1]
    a10, a11 = payoff_a[1][0], payoff_a[1][1]
    b00, b01 = payoff_b[0][0], payoff_b[0][1]
    b10, b11 = payoff_b[1][0], payoff_b[1][1]

    denom_q = (a00 - a01 - a10 + a11)
    denom_p = (b00 - b10 - b01 + b11)
    if abs(denom_q) < 1e-12 or abs(denom_p) < 1e-12:
        raise ValueError("game has no unique completely mixed equilibrium")
    q = (a11 - a01) / denom_q
    p = (b11 - b10) / denom_p
    if not (0.0 <= p <= 1.0 and 0.0 <= q <= 1.0):
        raise ValueError("indifference point lies outside probability simplex")
    return (p, 1.0 - p), (q, 1.0 - q)


def shapley_value(players: Sequence[int], v: Callable[[frozenset[int]], float]) -> dict[int, float]:
    """Exact Shapley value allocation via permutation marginal contributions."""
    player_list = list(players)
    n = len(player_list)
    if n == 0:
        return {}
    shapley = {p: 0.0 for p in player_list}
    count = 0
    for perm in permutations(player_list):
        count += 1
        coalition: set[int] = set()
        prev_val = v(frozenset())
        for player in perm:
            coalition.add(player)
            curr_val = v(frozenset(coalition))
            shapley[player] += curr_val - prev_val
            prev_val = curr_val
    return {p: val / count for p, val in shapley.items()}
