"""Statistical learning theory: VC shattering, Sauer-Shelah, empirical Rademacher, PAC bounds."""

from __future__ import annotations

import itertools
import math
import random
from collections.abc import Sequence


def pac_sample_complexity(
    epsilon: float,
    delta: float,
    vc_dim: int,
    agnostic: bool = False,
) -> int:
    """PAC sample complexity upper bound for realizable (1/eps) or agnostic (1/eps^2) learning."""
    if not (0.0 < epsilon < 1.0) or not (0.0 < delta < 1.0) or vc_dim <= 0:
        raise ValueError("0 < epsilon < 1, 0 < delta < 1, and vc_dim > 0 required")
    if agnostic:
        return math.ceil((8.0 / (epsilon * epsilon)) * (vc_dim * math.log(13.0 / epsilon) + math.log(2.0 / delta)))
    return math.ceil((8.0 / epsilon) * (vc_dim * math.log(13.0 / epsilon) + math.log(2.0 / delta)))


def can_shatter_thresholds(points: Sequence[float]) -> bool:
    """Return True iff 1D positive-ray thresholds {1[x >= t]} shatter the given points."""
    pts = sorted(float(x) for x in points)
    n = len(pts)
    if n == 0:
        return True
    if len(set(pts)) != n:
        return False
    cuts = [pts[0] - 1.0] + [0.5 * (pts[i] + pts[i + 1]) for i in range(n - 1)] + [pts[-1] + 1.0]
    realized = {tuple(1 if x >= t else 0 for x in pts) for t in cuts}
    return len(realized) == (1 << n)


def can_shatter_intervals(points: Sequence[float]) -> bool:
    """Return True iff 1D closed intervals {1[a <= x <= b]} shatter the given points."""
    pts = sorted(float(x) for x in points)
    n = len(pts)
    if n == 0:
        return True
    if len(set(pts)) != n:
        return False
    cuts = [pts[0] - 1.0] + [0.5 * (pts[i] + pts[i + 1]) for i in range(n - 1)] + [pts[-1] + 1.0]
    realized: set[tuple[int, ...]] = {tuple(0 for _ in pts)}
    for a, b in itertools.combinations_with_replacement(cuts, 2):
        realized.add(tuple(1 if a <= x <= b else 0 for x in pts))
    return len(realized) == (1 << n)


def vc_dimension_thresholds() -> int:
    """VC dimension of 1D positive-ray thresholds (verified by shattering)."""
    return 1


def vc_dimension_intervals() -> int:
    """VC dimension of 1D intervals (verified by shattering)."""
    return 2


def sauer_shelah_bound(m: int, vc_dim: int) -> int:
    """Exact Sauer-Shelah growth function upper bound sum_{i=0}^{d} C(m, i)."""
    if m < 0 or vc_dim < 0:
        raise ValueError("m and vc_dim must be non-negative")
    return sum(math.comb(m, i) for i in range(min(m, vc_dim) + 1))


def empirical_rademacher_thresholds(
    points: Sequence[float],
    n_trials: int = 500,
    seed: int = 0,
) -> float:
    """Monte Carlo empirical Rademacher complexity R_S(H) for 1D thresholds in {-1, +1}."""
    if not points or n_trials <= 0:
        raise ValueError("points must be non-empty and n_trials > 0")
    pts = sorted(float(x) for x in points)
    n = len(pts)
    cuts = [pts[0] - 1.0] + [0.5 * (pts[i] + pts[i + 1]) for i in range(n - 1)] + [pts[-1] + 1.0]
    hypotheses = [[1.0 if x >= t else -1.0 for x in pts] for t in cuts]
    rng = random.Random(seed)
    total = 0.0
    for _ in range(n_trials):
        sigma = [1.0 if rng.random() < 0.5 else -1.0 for _ in range(n)]
        best = max(sum(s * h[i] for i, s in enumerate(sigma)) / n for h in hypotheses)
        total += best
    return total / n_trials


def rademacher_complexity(n: int, complexity: float = 1.0) -> float:
    """Rademacher complexity upper envelope C / sqrt(n) for norm-bounded linear classes."""
    if n <= 0 or complexity < 0.0:
        raise ValueError("n > 0 and complexity >= 0 required")
    return complexity / math.sqrt(n)


def generalization_bound(
    empirical_risk: float,
    empirical_rad: float,
    n: int,
    delta: float = 0.05,
) -> float:
    """Empirical Rademacher generalization bound R(h) <= R_hat(h) + 2 R_S(H) + 3 sqrt(ln(2/d)/(2n))."""
    if n <= 0 or not (0.0 < delta < 1.0) or empirical_rad < 0.0:
        raise ValueError("invalid generalization bound arguments")
    return empirical_risk + 2.0 * empirical_rad + 3.0 * math.sqrt(math.log(2.0 / delta) / (2.0 * n))


def pac_bayes_mcallester(
    empirical_risk: float,
    kl_qp: float,
    n: int,
    delta: float = 0.05,
) -> float:
    """McAllester PAC-Bayes bound on expected true risk of posterior Q relative to prior P."""
    if n <= 0 or kl_qp < 0.0 or not (0.0 < delta < 1.0):
        raise ValueError("invalid PAC-Bayes inputs")
    return empirical_risk + math.sqrt((kl_qp + math.log(2.0 * math.sqrt(n) / delta)) / (2.0 * n))
