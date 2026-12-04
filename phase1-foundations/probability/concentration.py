"""Concentration inequalities, exact Chernoff tails, and sample complexity bounds."""

from __future__ import annotations

import math


def hoeffding_bound(n: int, epsilon: float, a: float = 0.0, b: float = 1.0) -> float:
    """Two-sided Hoeffding bound P(|X_bar - E[X]| >= epsilon) <= 2 exp(-2 n eps^2 / (b-a)^2)."""
    if n <= 0 or epsilon < 0.0 or b <= a:
        raise ValueError("n > 0, epsilon >= 0, and b > a required")
    return 2.0 * math.exp(-2.0 * n * epsilon * epsilon / ((b - a) ** 2))


def chernoff_exact_upper(mu: float, delta: float) -> float:
    """Exact multiplicative Chernoff upper tail (exp(delta) / (1 + delta)^(1 + delta))^mu."""
    if mu < 0.0 or delta < 0.0:
        raise ValueError("mu >= 0 and delta >= 0 required")
    if delta == 0.0 or mu == 0.0:
        return 1.0
    log_bound = mu * (delta - (1.0 + delta) * math.log(1.0 + delta))
    return math.exp(log_bound)


def chernoff_bound(n: float, epsilon: float, p: float = 1.0) -> float:
    """Valid simplified upper-tail Chernoff bound for sum of independent Bernoulli variables.

    For mu = n * p:
    - 0 <= delta <= 1: exp(-mu * delta^2 / 3)
    - delta > 1:       exp(-mu * delta^2 / (2 + delta))
    """
    if n < 0.0 or epsilon < 0.0 or p < 0.0:
        raise ValueError("n, epsilon, and p must be non-negative")
    mu = n * p
    if epsilon <= 1.0:
        return math.exp(-mu * epsilon * epsilon / 3.0)
    return math.exp(-mu * epsilon * epsilon / (2.0 + epsilon))


def mcdiarmid_bound(n: int, epsilon: float, c: float) -> float:
    """One-sided McDiarmid bounded-differences bound P(f(X) - E[f(X)] >= eps) <= exp(-2 eps^2 / (n c^2))."""
    if n <= 0 or epsilon < 0.0 or c <= 0.0:
        raise ValueError("n > 0, epsilon >= 0, and c > 0 required")
    return math.exp(-2.0 * epsilon * epsilon / (n * c * c))


def bernstein_bound(n: int, epsilon: float, variance: float, bound_m: float) -> float:
    """Two-sided Bernstein bound for zero-mean variables bounded by |X_i| <= M."""
    if n <= 0 or epsilon < 0.0 or variance < 0.0 or bound_m <= 0.0:
        raise ValueError("invalid Bernstein parameters")
    denom = 2.0 * (variance + bound_m * epsilon / 3.0)
    return 2.0 * math.exp(-n * epsilon * epsilon / denom)


def kl_divergence_bernoulli(p: float, q: float) -> float:
    """Binary KL divergence D_KL(Bern(p) || Bern(q)) in nats with exact boundary semantics."""
    if not (0.0 <= p <= 1.0 and 0.0 <= q <= 1.0):
        raise ValueError("p and q must lie in [0, 1]")
    total = 0.0
    if p > 0.0:
        if q == 0.0:
            return math.inf
        total += p * math.log(p / q)
    if p < 1.0:
        if q == 1.0:
            return math.inf
        total += (1.0 - p) * math.log((1.0 - p) / (1.0 - q))
    return total


def sample_complexity_pac(epsilon: float, delta: float, vc_dim: int) -> int:
    """Realizable PAC sample complexity upper bound (VC-dimension form)."""
    if not (0.0 < epsilon < 1.0) or not (0.0 < delta < 1.0) or vc_dim <= 0:
        raise ValueError("0 < epsilon < 1, 0 < delta < 1, and vc_dim > 0 required")
    return math.ceil((8.0 / epsilon) * (vc_dim * math.log(13.0 / epsilon) + math.log(2.0 / delta)))
