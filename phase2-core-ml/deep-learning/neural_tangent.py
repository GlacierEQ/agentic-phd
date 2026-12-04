"""Neural Tangent Kernel (analytical & empirical finite-width ReLU) and ridgeless double descent."""

from __future__ import annotations

import math
import random
from collections.abc import Sequence


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))


def _norm(v: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def ntk_relu_kernel(x: Sequence[float], y: Sequence[float]) -> float:
    """Exact infinite-width two-layer ReLU NTK Theta(x, y) = ||x|| ||y|| (k1(th) + cos(th) k0(th)).

    Normalized with standard NTK parameterization (1/sqrt(m) hidden scaling, W ~ N(0, 1)):
    k0(theta) = (pi - theta) / (2 pi),
    k1(theta) = (sin(theta) + (pi - theta) cos(theta)) / (2 pi).
    At x = y (||x|| = 1, theta = 0): k0 = 1/2, k1 = 1/2 -> Theta(x, x) = 1.0.
    At x _|_ y (||x|| = ||y|| = 1, theta = pi/2): k1 = 1/(2 pi), cos = 0 -> 1/(2 pi).
    """
    if len(x) != len(y) or not x:
        raise ValueError("x and y must be non-empty vectors of equal dimension")
    nx = _norm(x)
    ny = _norm(y)
    if nx == 0.0 or ny == 0.0:
        return 0.0
    cos_theta = max(-1.0, min(1.0, _dot(x, y) / (nx * ny)))
    theta = math.acos(cos_theta)
    k0 = (math.pi - theta) / (2.0 * math.pi)
    k1 = (math.sin(theta) + (math.pi - theta) * cos_theta) / (2.0 * math.pi)
    return nx * ny * (k1 + cos_theta * k0)


def empirical_two_layer_relu_ntk(
    x: Sequence[float],
    y: Sequence[float],
    width: int = 512,
    seed: int = 0,
) -> float:
    """Empirical NTK <grad_theta f(x), grad_theta f(y)> for a width-m 2-layer ReLU MLP."""
    if len(x) != len(y) or not x or width <= 0:
        raise ValueError("invalid inputs or width")
    d = len(x)
    rng = random.Random(seed)
    scale = 1.0 / width
    ntk_sum = 0.0
    xy_dot = _dot(x, y)
    for _ in range(width):
        w = [rng.gauss(0.0, 1.0) for _ in range(d)]
        a_out = rng.gauss(0.0, 1.0)
        hx = _dot(w, x)
        hy = _dot(w, y)
        rx = hx if hx > 0.0 else 0.0
        ry = hy if hy > 0.0 else 0.0
        ind_x = 1.0 if hx > 0.0 else 0.0
        ind_y = 1.0 if hy > 0.0 else 0.0
        ntk_sum += rx * ry + (a_out * a_out) * ind_x * ind_y * xy_dot
    return scale * ntk_sum


def _solve_linear(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    aug = [a[i][:] + [b[i]] for i in range(n)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        diag = aug[col][col]
        if abs(diag) < 1e-14:
            diag = 1e-14
        for j in range(col, n + 1):
            aug[col][j] /= diag
        for r in range(n):
            if r != col:
                factor = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= factor * aug[col][j]
    return [aug[i][n] for i in range(n)]


def _min_norm_least_squares(x_mat: list[list[float]], y_vec: list[float]) -> list[float]:
    n, p = len(x_mat), len(x_mat[0])
    ridge = 1e-9
    if p <= n:
        xtx = [
            [
                sum(x_mat[k][i] * x_mat[k][j] for k in range(n)) + (ridge if i == j else 0.0)
                for j in range(p)
            ]
            for i in range(p)
        ]
        xty = [sum(x_mat[k][i] * y_vec[k] for k in range(n)) for i in range(p)]
        return _solve_linear(xtx, xty)
    xxt = [
        [
            sum(x_mat[i][k] * x_mat[j][k] for k in range(p)) + (ridge if i == j else 0.0)
            for j in range(n)
        ]
        for i in range(n)
    ]
    alpha = _solve_linear(xxt, y_vec)
    return [sum(x_mat[i][j] * alpha[i] for i in range(n)) for j in range(p)]


def ridgeless_double_descent_risk(
    n_train: int,
    n_features: int,
    noise_std: float = 0.25,
    n_test: int = 80,
    seed: int = 0,
) -> float:
    """Empirical test MSE of minimum-norm ridgeless regression reproducing double descent."""
    if n_train <= 1 or n_features <= 0 or n_test <= 0 or noise_std < 0.0:
        raise ValueError("invalid double descent dimensions")
    rng = random.Random(seed)
    true_dim = min(5, n_features)
    beta_true = [1.0 / math.sqrt(true_dim) if j < true_dim else 0.0 for j in range(n_features)]
    x_tr = [[rng.gauss(0.0, 1.0) for _ in range(n_features)] for _ in range(n_train)]
    y_tr = [_dot(row, beta_true) + rng.gauss(0.0, noise_std) for row in x_tr]
    w_hat = _min_norm_least_squares(x_tr, y_tr)

    x_te = [[rng.gauss(0.0, 1.0) for _ in range(n_features)] for _ in range(n_test)]
    mse = 0.0
    for row in x_te:
        y_true = _dot(row, beta_true)
        y_pred = _dot(row, w_hat)
        mse += (y_pred - y_true) ** 2
    return mse / n_test
