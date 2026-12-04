"""Variational inference: Gaussian KL, ELBO, CAVI on 1D Bayesian GMM, and Bethe free energy."""

from __future__ import annotations

import math
import random
from collections.abc import Sequence


def elbo(reconstruction_log_prob: float, kl_divergence: float) -> float:
    """Evidence Lower Bound: ELBO = E_q[log p(x | z)] - KL(q(z) || p(z))."""
    return reconstruction_log_prob - kl_divergence


def kl_gaussian(mu_q: float, sigma_q: float, mu_p: float = 0.0, sigma_p: float = 1.0) -> float:
    """Closed-form KL(N(mu_q, sigma_q^2) || N(mu_p, sigma_p^2)) in nats."""
    if sigma_q <= 0.0 or sigma_p <= 0.0:
        raise ValueError("standard deviations must be positive")
    return (
        math.log(sigma_p / sigma_q)
        + (sigma_q * sigma_q + (mu_q - mu_p) ** 2) / (2.0 * sigma_p * sigma_p)
        - 0.5
    )


def reparameterize(mu: float, log_var: float, epsilon: float) -> float:
    """Reparameterization trick sample z = mu + exp(0.5 * log_var) * epsilon."""
    return mu + math.exp(0.5 * log_var) * epsilon


def _compute_gmm_elbo(
    data: Sequence[float],
    phi: list[list[float]],
    m_k: list[float],
    s2_k: list[float],
    prior_var: float,
) -> float:
    k_cnt = len(m_k)
    n = len(data)
    elbo_val = 0.0
    for k in range(k_cnt):
        elbo_val -= 0.5 * (
            (m_k[k] * m_k[k] + s2_k[k]) / prior_var
            - 1.0
            - math.log(s2_k[k] / prior_var)
        )
    for i in range(n):
        xi = data[i]
        for k in range(k_cnt):
            pik = phi[i][k]
            if pik > 1e-15:
                exp_ll = -0.5 * (
                    math.log(2.0 * math.pi)
                    + (xi - m_k[k]) ** 2
                    + s2_k[k]
                )
                elbo_val += pik * (exp_ll - math.log(k_cnt) - math.log(pik))
    return elbo_val


def cavi_gaussian_mixture_1d(
    data: Sequence[float],
    n_components: int = 2,
    prior_var: float = 10.0,
    max_iter: int = 50,
    tol: float = 1e-7,
    seed: int = 0,
) -> tuple[list[float], list[float]]:
    """Coordinate Ascent Variational Inference (Blei, Kucukelbir & McAuliffe 2017) for 1D GMM."""
    if not data or n_components < 1 or prior_var <= 0.0:
        raise ValueError("data must be non-empty, n_components >= 1, prior_var > 0")
    n = len(data)
    rng = random.Random(seed)
    lo, hi = min(data), max(data)
    m_k = [lo + (hi - lo) * (k + 0.5) / n_components + rng.gauss(0.0, 0.05) for k in range(n_components)]
    s2_k = [1.0] * n_components
    phi = [[1.0 / n_components] * n_components for _ in range(n)]
    elbos: list[float] = []

    for _ in range(max_iter):
        for i, xi in enumerate(data):
            logits = [xi * m_k[k] - 0.5 * (m_k[k] * m_k[k] + s2_k[k]) for k in range(n_components)]
            max_l = max(logits)
            exps = [math.exp(val - max_l) for val in logits]
            denom = sum(exps)
            phi[i] = [e / denom for e in exps]

        for k in range(n_components):
            nk = sum(phi[i][k] for i in range(n))
            s2_k[k] = 1.0 / (1.0 / prior_var + nk)
            m_k[k] = s2_k[k] * sum(phi[i][k] * data[i] for i in range(n))

        curr_elbo = _compute_gmm_elbo(data, phi, m_k, s2_k, prior_var)
        elbos.append(curr_elbo)
        if len(elbos) > 1 and abs(elbos[-1] - elbos[-2]) < tol:
            break
    return m_k, elbos


def bethe_free_energy_graph(
    node_beliefs: Sequence[Sequence[float]],
    factor_beliefs: Sequence[Sequence[Sequence[float]]],
    factor_energies: Sequence[Sequence[Sequence[float]]],
    node_degrees: Sequence[int],
) -> float:
    """Exact Bethe Free Energy F_Bethe = U_Bethe - H_Bethe over pairwise factor/node beliefs."""
    if len(node_beliefs) != len(node_degrees):
        raise ValueError("node_beliefs and node_degrees must match length")
    if len(factor_beliefs) != len(factor_energies):
        raise ValueError("factor_beliefs and factor_energies must match length")
    u_bethe = 0.0
    h_factors = 0.0
    for fb, fe in zip(factor_beliefs, factor_energies, strict=True):
        for row_b, row_e in zip(fb, fe, strict=True):
            for bij, eij in zip(row_b, row_e, strict=True):
                if bij > 0.0:
                    u_bethe += bij * eij
                    h_factors -= bij * math.log(bij)
    h_nodes = 0.0
    for nb, deg in zip(node_beliefs, node_degrees, strict=True):
        entropy_i = -sum(bi * math.log(bi) for bi in nb if bi > 0.0)
        h_nodes += (deg - 1) * entropy_i
    return u_bethe - (h_factors - h_nodes)
