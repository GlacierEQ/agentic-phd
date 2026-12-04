from __future__ import annotations

import importlib.util
import math
import random
import sys
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent


def _load(rel_path: str) -> ModuleType:
    path = ROOT / rel_path
    name = "mod_" + rel_path.replace("/", "_").replace("-", "_").replace(".py", "")
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class Phase1FoundationsTests(unittest.TestCase):
    def test_concentration_bounds_fix_chernoff_mcdiarmid_kl_and_empirical_tails(self) -> None:
        conc = _load("phase1-foundations/probability/concentration.py")

        self.assertAlmostEqual(conc.hoeffding_bound(1000, 0.05), 2.0 * math.exp(-5.0), places=12)
        self.assertAlmostEqual(conc.chernoff_bound(100.0, 2.0), math.exp(-100.0), places=12)
        self.assertAlmostEqual(
            conc.chernoff_bound(100.0, 0.5), math.exp(-100.0 * 0.25 / 3.0), places=12
        )
        self.assertGreaterEqual(conc.chernoff_bound(100.0, 2.0), conc.chernoff_exact_upper(100.0, 2.0))

        mc_small = conc.mcdiarmid_bound(10, 0.5, 1.0)
        mc_large = conc.mcdiarmid_bound(40, 0.5, 1.0)
        self.assertGreater(mc_large, mc_small)
        self.assertAlmostEqual(mc_small, math.exp(-2.0 * 0.25 / 10.0), places=12)

        self.assertTrue(math.isinf(conc.kl_divergence_bernoulli(0.5, 0.0)))
        self.assertTrue(math.isinf(conc.kl_divergence_bernoulli(0.5, 1.0)))
        self.assertAlmostEqual(conc.kl_divergence_bernoulli(0.0, 0.5), math.log(2.0), places=12)
        self.assertTrue(math.isinf(conc.kl_divergence_bernoulli(0.0, 1.0)))

        rng = random.Random(42)
        n_samples = 60
        eps = 0.2
        exceedances = 0
        trials = 4000
        for _ in range(trials):
            mean = sum(rng.random() for _ in range(n_samples)) / n_samples
            if abs(mean - 0.5) >= eps:
                exceedances += 1
        self.assertLessEqual(exceedances / trials, conc.hoeffding_bound(n_samples, eps))

    def test_information_theory_consistent_bits_gibbs_chain_rule_and_blahut_arimoto(self) -> None:
        info = _load("phase1-foundations/information-theory/entropy.py")

        p = [0.25, 0.75]
        q = [0.5, 0.5]
        h_p = info.entropy(p)
        d_kl = info.kl_divergence(p, q)
        ce = info.cross_entropy(p, q)
        self.assertGreaterEqual(d_kl, 0.0)
        self.assertAlmostEqual(ce, h_p + d_kl, places=12)
        self.assertTrue(math.isinf(info.kl_divergence([0.5, 0.5], [1.0, 0.0])))
        self.assertTrue(math.isinf(info.cross_entropy([0.5, 0.5], [1.0, 0.0])))

        joint = [[0.25, 0.25], [0.0, 0.5]]
        mi = info.mutual_information(joint)
        self.assertAlmostEqual(mi, 0.31127812445913283, places=9)

        jsd = info.jensen_shannon_divergence([0.5, 0.5], [1.0, 0.0])
        self.assertGreater(jsd, 0.0)
        self.assertLessEqual(jsd, 1.0)

        self.assertTrue(math.isinf(info.rate_distortion_gaussian(1.0, 0.0)))
        with self.assertRaises(ValueError):
            info.rate_distortion_gaussian(1.0, -0.1)

        p_flip = 0.11
        bsc = [[1.0 - p_flip, p_flip], [p_flip, 1.0 - p_flip]]
        cap = info.blahut_arimoto_capacity(bsc)
        self.assertAlmostEqual(cap, info.channel_capacity_bsc(p_flip), places=6)

    def test_spectral_jacobi_eig_full_svd_qr_and_nullspace_safe_norm(self) -> None:
        spec = _load("phase1-foundations/linear-algebra/spectral.py")

        sym = [[4.0, 1.0, 2.0], [1.0, 3.0, 0.5], [2.0, 0.5, 5.0]]
        vals, vecs = spec.jacobi_symmetric_eigen(sym)
        for k in range(3):
            v = [vecs[i][k] for i in range(3)]
            av = [sum(sym[i][j] * v[j] for j in range(3)) for i in range(3)]
            for i in range(3):
                self.assertAlmostEqual(av[i], vals[k] * v[i], places=8)

        a = [[3.0, 2.0, 2.0], [2.0, 3.0, -2.0]]
        u, s, vt = spec.svd(a)
        self.assertEqual(len(s), 2)
        self.assertAlmostEqual(s[0], 5.0, places=8)
        self.assertAlmostEqual(s[1], 3.0, places=8)
        for i in range(2):
            for j in range(3):
                rec = sum(u[i][k] * s[k] * vt[k][j] for k in range(len(s)))
                self.assertAlmostEqual(rec, a[i][j], places=8)

        self.assertAlmostEqual(spec.spectral_norm_approx([[2.0, -1.0], [-1.0, 2.0]]), 3.0, places=3)
        self.assertAlmostEqual(spec.spectral_norm_approx([[0.0, 0.0], [0.0, 0.0]]), 0.0, places=12)
        self.assertEqual(spec.matrix_rank([[1e-12, 1.0], [1.0, 1.0]]), 2)

        rank1 = [[1.1, 2.2, 3.3], [2.2, 4.4, 6.6], [3.3, 6.6, 9.9]]
        u_r1, s_r1, vt_r1 = spec.svd(rank1)
        for i in range(3):
            for j in range(3):
                dot = sum(u_r1[r][i] * u_r1[r][j] for r in range(3))
                self.assertAlmostEqual(dot, 1.0 if i == j else 0.0, places=9)
                rec = sum(u_r1[i][k] * s_r1[k] * vt_r1[k][j] for k in range(3))
                self.assertAlmostEqual(rec, rank1[i][j], places=8)

    def test_optimization_bfgs_cg_and_real_augmented_lagrangian(self) -> None:
        opt = _load("phase1-foundations/optimization/gradient_methods.py")

        def rosen(x: list[float]) -> float:
            return (1.0 - x[0]) ** 2 + 100.0 * (x[1] - x[0] * x[0]) ** 2

        def grad_rosen(x: list[float]) -> list[float]:
            dx0 = -2.0 * (1.0 - x[0]) - 400.0 * x[0] * (x[1] - x[0] * x[0])
            dx1 = 200.0 * (x[1] - x[0] * x[0])
            return [dx0, dx1]

        x_star, _hist = opt.bfgs(rosen, grad_rosen, [-1.2, 1.0], tol=1e-7, max_iter=300)
        self.assertAlmostEqual(x_star[0], 1.0, places=3)
        self.assertAlmostEqual(x_star[1], 1.0, places=3)

        a_spd = [[4.0, 1.0], [1.0, 3.0]]
        b_vec = [1.0, 2.0]
        x_cg = opt.conjugate_gradient(a_spd, b_vec)
        self.assertAlmostEqual(x_cg[0], 1.0 / 11.0, places=9)
        self.assertAlmostEqual(x_cg[1], 7.0 / 11.0, places=9)

        x_lag, lam = opt.lagrangian_optimize(
            f=lambda x: (x[0] - 2.0) ** 2 + (x[1] - 3.0) ** 2,
            grad_f=lambda x: [2.0 * (x[0] - 2.0), 2.0 * (x[1] - 3.0)],
            g=lambda x: [x[0] + x[1] - 1.0],
            grad_g=lambda _x: [[1.0, 1.0]],
            x0=[0.0, 0.0],
        )
        self.assertAlmostEqual(x_lag[0], 0.0, places=2)
        self.assertAlmostEqual(x_lag[1], 1.0, places=2)
        self.assertLess(abs(x_lag[0] + x_lag[1] - 1.0), 1e-3)
        self.assertEqual(len(lam), 1)

    def test_complexity_dpll_sat_mixed_nash_and_dp_subset_sum(self) -> None:
        comp = _load("phase1-foundations/complexity-theory/complexity.py")

        tie_a = [[1.0, 1.0], [1.0, 1.0]]
        tie_b = [[1.0, 1.0], [1.0, 1.0]]
        self.assertEqual(len(comp.nash_equilibrium_2x2(tie_a, tie_b)), 4)

        mp_a = [[1.0, -1.0], [-1.0, 1.0]]
        mp_b = [[-1.0, 1.0], [1.0, -1.0]]
        p_mix, q_mix = comp.mixed_nash_2x2(mp_a, mp_b)
        self.assertAlmostEqual(p_mix[0], 0.5, places=9)
        self.assertAlmostEqual(q_mix[0], 0.5, places=9)

        sat_cnf = [[1, 2], [-1, 3], [-2, -3], [1, -3]]
        model = comp.solve_sat_dpll(sat_cnf)
        self.assertIsNotNone(model)
        assert model is not None
        self.assertTrue(
            all(
                any((lit > 0 and model[abs(lit)]) or (lit < 0 and not model[abs(lit)]) for lit in c)
                for c in sat_cnf
            )
        )

        unsat_cnf = [[1, 2], [1, -2], [-1, 2], [-1, -2]]
        self.assertIsNone(comp.solve_sat_dpll(unsat_cnf))

        self.assertTrue(comp.subset_sum_dp([3, 34, 4, 12, 5, 2], 9))
        self.assertFalse(comp.subset_sum_dp([3, 34, 4, 12, 5, 2], 30))


if __name__ == "__main__":
    unittest.main()
