"""Spectral linear algebra: Jacobi symmetric eigensolver, full SVD, rank, and norms."""

from __future__ import annotations

import math
from collections.abc import Sequence

Matrix = list[list[float]]


def _to_matrix(a: Sequence[Sequence[float]]) -> Matrix:
    if not a or not a[0]:
        raise ValueError("matrix must be non-empty")
    cols = len(a[0])
    mat = [[float(x) for x in row] for row in a]
    if any(len(row) != cols for row in mat):
        raise ValueError("matrix must be rectangular")
    if any(not math.isfinite(x) for row in mat for x in row):
        raise ValueError("matrix entries must be finite")
    return mat


def _transpose(a: Matrix) -> Matrix:
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]


def _matmul(a: Matrix, b: Matrix) -> Matrix:
    m, k, n = len(a), len(a[0]), len(b[0])
    return [[sum(a[i][p] * b[p][j] for p in range(k)) for j in range(n)] for i in range(m)]


def _matvec(a: Matrix, v: list[float]) -> list[float]:
    return [sum(row[j] * v[j] for j in range(len(v))) for row in a]


def eigenvalues_2x2(a: float, b: float, c: float, d: float) -> tuple[complex, complex]:
    """Exact eigenvalues of a 2x2 real matrix [[a, b], [c, d]]."""
    trace = a + d
    det = a * d - b * c
    disc = trace * trace - 4.0 * det
    if disc >= 0.0:
        s = math.sqrt(disc)
        return (complex(0.5 * (trace + s), 0.0), complex(0.5 * (trace - s), 0.0))
    s = math.sqrt(-disc)
    return (complex(0.5 * trace, 0.5 * s), complex(0.5 * trace, -0.5 * s))


def frobenius_norm(a: Sequence[Sequence[float]]) -> float:
    """Frobenius norm ||A||_F = sqrt(sum A_ij^2)."""
    mat = _to_matrix(a)
    return math.sqrt(sum(x * x for row in mat for x in row))


def matrix_rank(a: Sequence[Sequence[float]], tol: float = 1e-10) -> int:
    """Numerical matrix rank via Gaussian elimination with true max-magnitude partial pivoting."""
    mat = _to_matrix(a)
    m, n = len(mat), len(mat[0])
    work = [row[:] for row in mat]
    rank = 0
    for col in range(n):
        if rank >= m:
            break
        pivot = max(range(rank, m), key=lambda r: abs(work[r][col]))
        if abs(work[pivot][col]) <= tol:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        piv_val = work[rank][col]
        for r in range(rank + 1, m):
            factor = work[r][col] / piv_val
            for c in range(col, n):
                work[r][c] -= factor * work[rank][c]
        rank += 1
    return rank


def _jacobi_pivot(a: Matrix, n: int) -> tuple[int, int, float]:
    p, q, max_val = 0, 1, 0.0
    for i in range(n):
        for j in range(i + 1, n):
            val = abs(a[i][j])
            if val > max_val:
                max_val = val
                p, q = i, j
    return p, q, max_val


def _jacobi_rotate(a: Matrix, v: Matrix, p: int, q: int, n: int) -> None:
    app, aqq, apq = a[p][p], a[q][q], a[p][q]
    tau = (aqq - app) / (2.0 * apq)
    t = 1.0 / (tau + math.sqrt(1.0 + tau * tau)) if tau >= 0.0 else -1.0 / (-tau + math.sqrt(1.0 + tau * tau))
    c = 1.0 / math.sqrt(1.0 + t * t)
    s = t * c
    for k in range(n):
        if k != p and k != q:
            akp, akq = a[k][p], a[k][q]
            a[k][p] = a[p][k] = c * akp - s * akq
            a[k][q] = a[q][k] = s * akp + c * akq
    a[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
    a[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
    a[p][q] = a[q][p] = 0.0
    for k in range(n):
        vkp, vkq = v[k][p], v[k][q]
        v[k][p] = c * vkp - s * vkq
        v[k][q] = s * vkp + c * vkq


def jacobi_symmetric_eigen(
    a: Sequence[Sequence[float]],
    tol: float = 1e-12,
    max_iter: int = 2000,
) -> tuple[list[float], Matrix]:
    """Symmetric eigendecomposition A = V diag(lambda) V^T via cyclic Jacobi rotations."""
    mat = _to_matrix(a)
    n = len(mat)
    if len(mat[0]) != n:
        raise ValueError("symmetric matrix must be square")
    for i in range(n):
        for j in range(i + 1, n):
            if not math.isclose(mat[i][j], mat[j][i], rel_tol=1e-7, abs_tol=1e-9):
                raise ValueError("matrix must be symmetric")
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    if n == 1:
        return [mat[0][0]], v
    for _ in range(max_iter):
        p, q, max_off = _jacobi_pivot(mat, n)
        if max_off < tol:
            break
        _jacobi_rotate(mat, v, p, q, n)
    order = sorted(range(n), key=lambda idx: mat[idx][idx], reverse=True)
    evals = [mat[idx][idx] for idx in order]
    evecs = [[v[row][idx] for idx in order] for row in range(n)]
    return evals, evecs


def _orthonormal_complete(cols: list[list[float]], dim: int) -> list[list[float]]:
    basis = [c[:] for c in cols]
    for e_idx in range(dim):
        if len(basis) >= dim:
            break
        vec = [1.0 if i == e_idx else 0.0 for i in range(dim)]
        for b in basis:
            dot = sum(vec[i] * b[i] for i in range(dim))
            vec = [vec[i] - dot * b[i] for i in range(dim)]
        norm = math.sqrt(sum(x * x for x in vec))
        if norm > 1e-10:
            basis.append([x / norm for x in vec])
    return basis


def svd(a: Sequence[Sequence[float]], tol: float = 1e-12) -> tuple[Matrix, list[float], Matrix]:
    """Thin Singular Value Decomposition A = U diag(S) V^T for arbitrary real m x n matrix."""
    mat = _to_matrix(a)
    m, n = len(mat), len(mat[0])
    k = min(m, n)
    at = _transpose(mat)
    ata = _matmul(at, mat)
    _evals, v_mat = jacobi_symmetric_eigen(ata, tol=tol)

    v_cols = [[v_mat[row][col] for row in range(n)] for col in range(k)]
    av_cols = [_matvec(mat, vc) for vc in v_cols]
    s_vals = [math.sqrt(sum(x * x for x in av)) for av in av_cols]
    max_s = max(s_vals) if s_vals else 0.0
    cutoff = max(tol, 1e-11 * max_s)

    u_cols: list[list[float]] = []
    for idx in range(k):
        if s_vals[idx] > cutoff:
            vec = [x / s_vals[idx] for x in av_cols[idx]]
            for prev in u_cols:
                proj = sum(vec[r] * prev[r] for r in range(m))
                vec = [vec[r] - proj * prev[r] for r in range(m)]
            v_norm = math.sqrt(sum(x * x for x in vec))
            if v_norm > 1e-10:
                u_cols.append([x / v_norm for x in vec])
            else:
                s_vals[idx] = 0.0
        else:
            s_vals[idx] = 0.0
    if len(u_cols) < k:
        u_cols = _orthonormal_complete(u_cols, m)[:k]

    u_mat = [[u_cols[col][row] for col in range(k)] for row in range(m)]
    vt_mat = [v_cols[row][:] for row in range(k)]
    return u_mat, s_vals, vt_mat


def svd_2x2(a: float, b: float, c: float, d: float) -> tuple[Matrix, list[float], Matrix]:
    """Full 2x2 SVD returning (U, singular_values, V^T)."""
    return svd([[a, b], [c, d]])


def spectral_norm_approx(
    a: Sequence[Sequence[float]],
    iterations: int = 80,
    tol: float = 1e-10,
) -> float:
    """Largest singular value ||A||_2 via multi-start power iteration (nullspace-safe)."""
    mat = _to_matrix(a)
    if frobenius_norm(mat) == 0.0:
        return 0.0
    n = len(mat[0])
    at = _transpose(mat)
    best = 0.0
    starts: list[list[float]] = [[1.0 if j == i else 0.0 for j in range(n)] for i in range(n)]
    starts.append([1.0 / math.sqrt(n)] * n)

    for init in starts:
        v = init[:]
        prev = 0.0
        for _ in range(iterations):
            av = _matvec(mat, v)
            norm_av = math.sqrt(sum(x * x for x in av))
            if norm_av == 0.0:
                break
            atav = _matvec(at, av)
            norm_atav = math.sqrt(sum(x * x for x in atav))
            if norm_atav == 0.0:
                break
            v = [x / norm_atav for x in atav]
            if abs(norm_av - prev) < tol * max(1.0, norm_av):
                prev = norm_av
                break
            prev = norm_av
        best = max(best, prev)
    return best
