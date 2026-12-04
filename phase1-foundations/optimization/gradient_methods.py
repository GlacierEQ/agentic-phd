"""Numerical optimization: Armijo GD, BFGS, Conjugate Gradient, and Augmented Lagrangian."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

Vector = list[float]
ScalarFunc = Callable[[Vector], float]
GradFunc = Callable[[Vector], Vector]


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))


def _norm(v: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def _armijo_line_search(
    f: ScalarFunc,
    x: Vector,
    fx: float,
    g: Vector,
    direction: Vector,
    c1: float = 1e-4,
    max_backtracks: int = 40,
) -> float:
    slope = _dot(g, direction)
    if slope >= 0.0:
        return 1e-4
    alpha = 1.0
    for _ in range(max_backtracks):
        x_next = [x[i] + alpha * direction[i] for i in range(len(x))]
        if f(x_next) <= fx + c1 * alpha * slope:
            return alpha
        alpha *= 0.5
    return alpha


def gradient_descent(
    f: ScalarFunc,
    grad_f: GradFunc,
    x0: Sequence[float],
    lr: float = 0.01,
    steps: int = 1000,
    tol: float = 1e-8,
    use_line_search: bool = True,
) -> tuple[Vector, list[float]]:
    """Multi-dimensional gradient descent with optional Armijo backtracking line search."""
    x = [float(v) for v in x0]
    history = [f(x)]
    for _ in range(steps):
        g = grad_f(x)
        if _norm(g) < tol:
            break
        direction = [-gi for gi in g]
        step = _armijo_line_search(f, x, history[-1], g, direction) if use_line_search else lr
        x = [x[i] + step * direction[i] for i in range(len(x))]
        history.append(f(x))
    return x, history


def sgd_momentum(
    x: float,
    grad: float,
    lr: float = 0.01,
    momentum: float = 0.9,
    velocity: float = 0.0,
) -> tuple[float, float]:
    """Single scalar SGD step with classical Polyak momentum."""
    v = momentum * velocity - lr * grad
    return x + v, v


def adam_step(
    x: float,
    grad: float,
    m: float,
    v: float,
    t: int,
    lr: float = 0.001,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[float, float, float]:
    """Single scalar Adam update with t >= 1 validation."""
    if t < 1:
        raise ValueError("Adam time step t must be >= 1")
    m_new = beta1 * m + (1.0 - beta1) * grad
    v_new = beta2 * v + (1.0 - beta2) * grad * grad
    m_hat = m_new / (1.0 - beta1**t)
    v_hat = v_new / (1.0 - beta2**t)
    return x - lr * m_hat / (math.sqrt(v_hat) + eps), m_new, v_new


def newton_step(
    f_grad: Callable[[float], float],
    f_hess: Callable[[float], float],
    x: float,
) -> float:
    """1D Newton optimization step x_{k+1} = x_k - f'(x_k) / f''(x_k)."""
    h = f_hess(x)
    if abs(h) < 1e-15:
        raise ValueError("zero or near-zero Hessian in newton_step")
    return x - f_grad(x) / h


def bfgs(
    f: ScalarFunc,
    grad_f: GradFunc,
    x0: Sequence[float],
    tol: float = 1e-7,
    max_iter: int = 200,
) -> tuple[Vector, list[float]]:
    """Quasi-Newton BFGS minimization with Armijo backtracking line search."""
    x = [float(v) for v in x0]
    n = len(x)
    inv_h = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    g = grad_f(x)
    fx = f(x)
    history = [fx]

    for _ in range(max_iter):
        if _norm(g) < tol:
            break
        direction = [-sum(inv_h[i][j] * g[j] for j in range(n)) for i in range(n)]
        if _dot(direction, g) >= 0.0:
            direction = [-gi for gi in g]
        alpha = _armijo_line_search(f, x, fx, g, direction)
        s = [alpha * d for d in direction]
        x_next = [x[i] + s[i] for i in range(n)]
        g_next = grad_f(x_next)
        y = [g_next[i] - g[i] for i in range(n)]
        sy = _dot(s, y)
        if sy > 1e-12:
            rho = 1.0 / sy
            hy = [sum(inv_h[i][j] * y[j] for j in range(n)) for i in range(n)]
            yhy = _dot(y, hy)
            for i in range(n):
                for j in range(n):
                    inv_h[i][j] += (
                        (1.0 + rho * yhy) * rho * s[i] * s[j]
                        - rho * (hy[i] * s[j] + s[i] * hy[j])
                    )
        x, g, fx = x_next, g_next, f(x_next)
        history.append(fx)
    return x, history


def conjugate_gradient(
    a: Sequence[Sequence[float]],
    b: Sequence[float],
    tol: float = 1e-12,
    max_iter: int | None = None,
) -> Vector:
    """Solve symmetric positive-definite linear system A x = b via Conjugate Gradient."""
    n = len(b)
    if n == 0 or len(a) != n or any(len(row) != n for row in a):
        raise ValueError("A must be square matching len(b)")
    x = [0.0] * n
    r = [float(bi) for bi in b]
    p = r[:]
    rs_old = _dot(r, r)
    iters = max_iter if max_iter is not None else max(10 * n, 100)
    for _ in range(iters):
        if math.sqrt(rs_old) < tol:
            break
        ap = [sum(a[i][j] * p[j] for j in range(n)) for i in range(n)]
        pap = _dot(p, ap)
        if pap <= 0.0:
            raise ValueError("matrix A is not symmetric positive-definite")
        alpha = rs_old / pap
        x = [x[i] + alpha * p[i] for i in range(n)]
        r = [r[i] - alpha * ap[i] for i in range(n)]
        rs_new = _dot(r, r)
        if math.sqrt(rs_new) < tol:
            break
        beta = rs_new / rs_old
        p = [r[i] + beta * p[i] for i in range(n)]
        rs_old = rs_new
    return x


def lagrangian_optimize(
    f: ScalarFunc,
    grad_f: GradFunc,
    g: Callable[[Vector], Vector],
    grad_g: Callable[[Vector], list[Vector]],
    x0: Sequence[float],
    rho_init: float = 1.0,
    outer_iters: int = 12,
    tol: float = 1e-6,
) -> tuple[Vector, Vector]:
    """Augmented Lagrangian solver for min f(x) subject to equality constraints g(x) = 0."""
    x = [float(v) for v in x0]
    m = len(g(x))
    lam = [0.0] * m
    rho = rho_init

    for _ in range(outer_iters):
        lam_cur = list(lam)
        rho_cur = rho

        def aug_obj(xv: Vector, lam_v: Vector = lam_cur, rho_v: float = rho_cur) -> float:
            gv = g(xv)
            pen = sum(lam_v[k] * gv[k] + 0.5 * rho_v * gv[k] * gv[k] for k in range(m))
            return f(xv) + pen

        def aug_grad(xv: Vector, lam_v: Vector = lam_cur, rho_v: float = rho_cur) -> Vector:
            gv = g(xv)
            gf = grad_f(xv)
            gg = grad_g(xv)
            out = list(gf)
            for k in range(m):
                coeff = lam_v[k] + rho_v * gv[k]
                for i in range(len(out)):
                    out[i] += coeff * gg[k][i]
            return out

        x, _ = bfgs(aug_obj, aug_grad, x, tol=1e-7, max_iter=150)
        gv = g(x)
        lam = [lam[k] + rho * gv[k] for k in range(m)]
        if _norm(gv) < tol:
            break
        rho *= 2.5
    return x, lam
