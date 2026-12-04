"""Information theory: Shannon entropy, KL/JSD, mutual information, and Blahut-Arimoto capacity."""

from __future__ import annotations

import math
from collections.abc import Sequence


def _validate_distribution(probs: Sequence[float], name: str = "distribution") -> list[float]:
    vals = [float(p) for p in probs]
    if not vals or any(not math.isfinite(p) or p < 0.0 for p in vals):
        raise ValueError(f"{name} must contain non-negative finite probabilities")
    total = sum(vals)
    if not math.isclose(total, 1.0, rel_tol=1e-6, abs_tol=1e-6):
        raise ValueError(f"{name} must sum to 1 (got {total})")
    return vals


def entropy(probs: Sequence[float], base: float = 2.0) -> float:
    """Shannon entropy H(P) in bits (base=2) or custom logarithm base."""
    if base <= 0.0 or base == 1.0:
        raise ValueError("base must be positive and not equal to 1")
    vals = _validate_distribution(probs, "probs")
    inv_log = 1.0 / math.log(base)
    return -sum(p * math.log(p) * inv_log for p in vals if p > 0.0)


def joint_entropy(joint: Sequence[Sequence[float]], base: float = 2.0) -> float:
    """Joint Shannon entropy H(X, Y)."""
    flat = [float(p) for row in joint for p in row]
    return entropy(flat, base=base)


def kl_divergence(p: Sequence[float], q: Sequence[float], base: float = 2.0) -> float:
    """Kullback-Leibler divergence D_KL(P || Q) in bits (returns inf if P not abs. cont. wrt Q)."""
    if base <= 0.0 or base == 1.0:
        raise ValueError("base must be positive and not equal to 1")
    pv = _validate_distribution(p, "p")
    qv = _validate_distribution(q, "q")
    if len(pv) != len(qv):
        raise ValueError("p and q must have the same length")
    inv_log = 1.0 / math.log(base)
    total = 0.0
    for pi, qi in zip(pv, qv, strict=True):
        if pi > 0.0:
            if qi == 0.0:
                return math.inf
            total += pi * math.log(pi / qi) * inv_log
    return max(0.0, total)


def cross_entropy(p: Sequence[float], q: Sequence[float], base: float = 2.0) -> float:
    """Cross-entropy H(P, Q) = H(P) + D_KL(P || Q) in consistent logarithm base."""
    if base <= 0.0 or base == 1.0:
        raise ValueError("base must be positive and not equal to 1")
    pv = _validate_distribution(p, "p")
    qv = _validate_distribution(q, "q")
    if len(pv) != len(qv):
        raise ValueError("p and q must have the same length")
    inv_log = 1.0 / math.log(base)
    total = 0.0
    for pi, qi in zip(pv, qv, strict=True):
        if pi > 0.0:
            if qi == 0.0:
                return math.inf
            total -= pi * math.log(qi) * inv_log
    return total


def jensen_shannon_divergence(p: Sequence[float], q: Sequence[float], base: float = 2.0) -> float:
    """Symmetric, bounded Jensen-Shannon divergence JSD(P || Q) in [0, 1] for base=2."""
    pv = _validate_distribution(p, "p")
    qv = _validate_distribution(q, "q")
    if len(pv) != len(qv):
        raise ValueError("p and q must have the same length")
    m = [0.5 * (pi + qi) for pi, qi in zip(pv, qv, strict=True)]
    return 0.5 * kl_divergence(pv, m, base=base) + 0.5 * kl_divergence(qv, m, base=base)


def mutual_information(joint: Sequence[Sequence[float]], base: float = 2.0) -> float:
    """Mutual information I(X; Y) = H(X) + H(Y) - H(X, Y) via exact marginalization."""
    if not joint or not joint[0]:
        raise ValueError("joint distribution must be non-empty")
    n_cols = len(joint[0])
    if any(len(row) != n_cols for row in joint):
        raise ValueError("joint table must be rectangular")
    px = [sum(row) for row in joint]
    py = [sum(joint[i][j] for i in range(len(joint))) for j in range(n_cols)]
    return max(0.0, entropy(px, base=base) + entropy(py, base=base) - joint_entropy(joint, base=base))


def channel_capacity_bsc(p: float) -> float:
    """Binary symmetric channel capacity C = 1 - H_2(p) in bits."""
    if not 0.0 <= p <= 1.0:
        raise ValueError("crossover probability p must lie in [0, 1]")
    return 1.0 - entropy([p, 1.0 - p], base=2.0)


def rate_distortion_gaussian(sigma2: float, d: float) -> float:
    """Rate-distortion function R(D) = max(0, 0.5 log2(sigma^2 / D)) in bits."""
    if sigma2 <= 0.0 or d < 0.0:
        raise ValueError("sigma2 > 0 and d >= 0 required")
    if d == 0.0:
        return math.inf
    if d >= sigma2:
        return 0.0
    return 0.5 * math.log2(sigma2 / d)


def blahut_arimoto_capacity(
    transition_matrix: Sequence[Sequence[float]],
    tol: float = 1e-10,
    max_iter: int = 500,
) -> float:
    """Compute discrete memoryless channel capacity (bits) via the Blahut-Arimoto algorithm."""
    if not transition_matrix or not transition_matrix[0]:
        raise ValueError("transition_matrix must be non-empty")
    m = len(transition_matrix)
    n = len(transition_matrix[0])
    w = [_validate_distribution(row, f"channel row {i}") for i, row in enumerate(transition_matrix)]
    if any(len(row) != n for row in w):
        raise ValueError("transition_matrix must be rectangular")

    p_x = [1.0 / m] * m
    for _ in range(max_iter):
        q_y = [sum(p_x[i] * w[i][j] for i in range(m)) for j in range(n)]
        c_vec: list[float] = []
        for i in range(m):
            kl_i = 0.0
            for j in range(n):
                if w[i][j] > 0.0 and q_y[j] > 0.0:
                    kl_i += w[i][j] * math.log2(w[i][j] / q_y[j])
            c_vec.append(2.0**kl_i)
        denom = sum(p_x[i] * c_vec[i] for i in range(m))
        i_low = math.log2(denom)
        i_up = math.log2(max(c_vec))
        if i_up - i_low < tol:
            return i_up
        p_x = [(p_x[i] * c_vec[i]) / denom for i in range(m)]
    q_y = [sum(p_x[i] * w[i][j] for i in range(m)) for j in range(n)]
    return sum(
        p_x[i] * w[i][j] * math.log2(w[i][j] / q_y[j])
        for i in range(m)
        for j in range(n)
        if w[i][j] > 0.0 and q_y[j] > 0.0
    )
