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


class Phase2CoreMLTests(unittest.TestCase):
    def test_causal_inference_iv_beats_confounded_ols_and_backdoor_solves_simpson(self) -> None:
        causal = _load("phase2-core-ml/causal-inference/do_calculus.py")

        rng = random.Random(123)
        true_beta = 2.5
        z_list: list[float] = []
        t_list: list[float] = []
        y_list: list[float] = []
        for _ in range(4000):
            z = rng.gauss(0.0, 1.0)
            u = rng.gauss(0.0, 1.5)
            t = 1.2 * z + 1.5 * u + rng.gauss(0.0, 0.3)
            y = true_beta * t + 2.0 * u + rng.gauss(0.0, 0.3)
            z_list.append(z)
            t_list.append(t)
            y_list.append(y)

        iv_est = causal.instrumental_variable_estimate(y_list, t_list, z_list)
        self.assertAlmostEqual(iv_est, true_beta, delta=0.12)

        p_y_given_x1_z = {0: 0.9, 1: 0.4}
        p_y_given_x0_z = {0: 0.8, 1: 0.3}
        p_z = {0: 0.5, 1: 0.5}
        ey_do1 = causal.backdoor_adjustment_discrete(p_y_given_x1_z, p_z)
        ey_do0 = causal.backdoor_adjustment_discrete(p_y_given_x0_z, p_z)
        self.assertAlmostEqual(ey_do1 - ey_do0, 0.1, places=12)

        dag = causal.CausalDAG({"Z": ["X", "Y"], "X": ["M"], "M": ["Y"], "Y": []})
        self.assertTrue(dag.is_d_separated("X", "Y", {"Z", "M"}))
        self.assertFalse(dag.is_d_separated("X", "Y", set()))
        self.assertTrue(dag.is_d_separated("X", "Y", {"Y"}))
        self.assertTrue(dag.is_d_separated("Y", "X", {"Y"}))
        self.assertFalse(dag.is_d_separated("X", "X", set()))

    def test_neural_tangent_analytical_matches_empirical_wide_mlp_and_double_descent(self) -> None:
        ntk = _load("phase2-core-ml/deep-learning/neural_tangent.py")

        x = [1.0, 0.0]
        y = [0.0, 1.0]
        k_xx = ntk.ntk_relu_kernel(x, x)
        k_xy = ntk.ntk_relu_kernel(x, y)
        self.assertAlmostEqual(k_xx, 1.0, places=9)
        self.assertAlmostEqual(k_xy, 1.0 / (2.0 * math.pi), places=9)

        emp = ntk.empirical_two_layer_relu_ntk(x, y, width=600, seed=7)
        self.assertAlmostEqual(emp, k_xy, delta=0.06)

        risk_under = ntk.ridgeless_double_descent_risk(n_train=30, n_features=10, noise_std=0.5, seed=9)
        risk_interp = ntk.ridgeless_double_descent_risk(n_train=30, n_features=30, noise_std=0.5, seed=9)
        risk_over = ntk.ridgeless_double_descent_risk(n_train=30, n_features=70, noise_std=0.5, seed=9)
        self.assertGreater(risk_interp, risk_under)
        self.assertGreater(risk_interp, risk_over)

    def test_variational_cavi_monotonic_elbo_and_bethe_free_energy(self) -> None:
        vi = _load("phase2-core-ml/graphical-models/variational.py")

        rng = random.Random(11)
        data = [rng.gauss(-3.0, 0.6) for _ in range(40)] + [rng.gauss(3.0, 0.6) for _ in range(40)]
        means, elbos = vi.cavi_gaussian_mixture_1d(data, n_components=2, max_iter=30, seed=3)
        for prev, curr in zip(elbos, elbos[1:], strict=False):
            self.assertGreaterEqual(curr, prev - 1e-6)
        sorted_means = sorted(means)
        self.assertAlmostEqual(sorted_means[0], -3.0, delta=0.35)
        self.assertAlmostEqual(sorted_means[1], 3.0, delta=0.35)

        bfe = vi.bethe_free_energy_graph(
            node_beliefs=[[0.5, 0.5], [0.5, 0.5]],
            factor_beliefs=[[[0.25, 0.25], [0.25, 0.25]]],
            factor_energies=[[[0.0, 0.0], [0.0, 0.0]]],
            node_degrees=[1, 1],
        )
        self.assertAlmostEqual(bfe, -2.0 * math.log(2.0), places=9)

    def test_pac_shattering_vc_dim_sauer_shelah_and_rademacher(self) -> None:
        pac = _load("phase2-core-ml/learning-theory/pac.py")

        self.assertTrue(pac.can_shatter_thresholds([]))
        self.assertTrue(pac.can_shatter_intervals([]))
        self.assertTrue(pac.can_shatter_thresholds([1.0]))
        self.assertFalse(pac.can_shatter_thresholds([1.0, 2.0]))
        self.assertTrue(pac.can_shatter_intervals([1.0, 2.0]))
        self.assertFalse(pac.can_shatter_intervals([1.0, 2.0, 3.0]))

        self.assertEqual(pac.sauer_shelah_bound(10, 2), 1 + 10 + 45)

        xs = [-2.0, -1.0, 0.0, 1.0, 2.0]
        rad = pac.empirical_rademacher_thresholds(xs, n_trials=400, seed=5)
        self.assertGreater(rad, 0.1)
        self.assertLessEqual(rad, 1.0)

    def test_rl_ppo_exp_ratio_value_iteration_and_tabular_q_learning(self) -> None:
        rl = _load("phase2-core-ml/reinforcement-learning/q_learning.py")

        self.assertAlmostEqual(rl.ppo_clip_loss(0.0, 1.5, epsilon=0.2), -1.5, places=12)
        self.assertAlmostEqual(rl.ppo_clip_loss(math.log(2.0), 1.0, epsilon=0.2), -1.2, places=12)

        mdp = rl.TabularMDP(
            n_states=4,
            n_actions=2,
            transitions={
                (0, 0): [(1.0, 0, 0.0)],
                (0, 1): [(1.0, 1, 0.0)],
                (1, 0): [(1.0, 0, 0.0)],
                (1, 1): [(1.0, 2, 0.0)],
                (2, 0): [(1.0, 1, 0.0)],
                (2, 1): [(1.0, 3, 1.0)],
                (3, 0): [(1.0, 3, 0.0)],
                (3, 1): [(1.0, 3, 0.0)],
            },
            gamma=0.9,
            terminal_states={3},
        )
        values, policy, residual = rl.value_iteration(mdp, tol=1e-10)
        self.assertLess(residual, 1e-10)
        self.assertAlmostEqual(values[2], 1.0, places=8)
        self.assertAlmostEqual(values[1], 0.9, places=8)
        self.assertAlmostEqual(values[0], 0.81, places=8)
        self.assertEqual(policy[:3], [1, 1, 1])

        q_table = rl.train_q_learning(mdp, start_state=0, episodes=300, alpha=0.2, eps=0.2, seed=42)
        self.assertGreater(q_table[0][1], q_table[0][0])
        self.assertAlmostEqual(q_table[2][1], 1.0, delta=0.05)

        v_td, traces = rl.td_lambda_step(
            [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], state=0, reward=1.0, next_state=1, alpha=0.1, gamma=0.9, lam=0.8
        )
        self.assertAlmostEqual(traces[0], 0.72, places=12)
        self.assertAlmostEqual(v_td[0], 0.1, places=12)


if __name__ == "__main__":
    unittest.main()
