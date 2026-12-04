"""Reinforcement learning: Tabular MDP, Value/Policy Iteration, Q-learning, TD(lambda), PPO."""

from __future__ import annotations

import math
import random
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field


@dataclass(frozen=True)
class TabularMDP:
    n_states: int
    n_actions: int
    transitions: Mapping[tuple[int, int], Sequence[tuple[float, int, float]]]
    gamma: float = 0.99
    terminal_states: set[int] = field(default_factory=set)


def q_learning_update(
    q_sa: float,
    reward: float,
    max_next_q: float,
    alpha: float = 0.1,
    gamma: float = 0.99,
) -> float:
    """Single-step off-policy Q-learning TD update."""
    return q_sa + alpha * (reward + gamma * max_next_q - q_sa)


def sarsa_update(
    q_sa: float,
    reward: float,
    next_q_sa: float,
    alpha: float = 0.1,
    gamma: float = 0.99,
) -> float:
    """Single-step on-policy SARSA TD update."""
    return q_sa + alpha * (reward + gamma * next_q_sa - q_sa)


def policy_gradient_loss(log_prob: float, advantage: float) -> float:
    """REINFORCE surrogate policy gradient loss -log pi(a|s) * A(s, a)."""
    return -log_prob * advantage


def ppo_clip_loss(
    log_prob_ratio: float,
    advantage: float,
    epsilon: float = 0.2,
) -> float:
    """Clipped PPO objective -min(r * A, clip(r, 1 - eps, 1 + eps) * A) with r = exp(log_ratio)."""
    if epsilon <= 0.0:
        raise ValueError("epsilon must be positive")
    ratio = math.exp(log_prob_ratio)
    clipped = max(1.0 - epsilon, min(1.0 + epsilon, ratio))
    return -min(ratio * advantage, clipped * advantage)


def td_lambda_step(
    values: Sequence[float],
    traces: Sequence[float],
    state: int,
    reward: float,
    next_state: int,
    alpha: float = 0.1,
    gamma: float = 0.99,
    lam: float = 0.8,
) -> tuple[list[float], list[float]]:
    """Backward-view TD(lambda) update with accumulating eligibility traces."""
    if len(values) != len(traces) or not values:
        raise ValueError("values and traces must have matching non-zero length")
    delta = reward + gamma * values[next_state] - values[state]
    new_traces = list(traces)
    new_traces[state] += 1.0
    new_values = [values[s] + alpha * delta * new_traces[s] for s in range(len(values))]
    decayed_traces = [gamma * lam * e for e in new_traces]
    return new_values, decayed_traces


def value_iteration(
    mdp: TabularMDP,
    tol: float = 1e-9,
    max_iter: int = 2000,
) -> tuple[list[float], list[int], float]:
    """Exact Bellman optimality Value Iteration returning (V*, pi*, final_residual)."""
    values = [0.0] * mdp.n_states
    residual = math.inf
    for _ in range(max_iter):
        next_v = [0.0] * mdp.n_states
        residual = 0.0
        for s in range(mdp.n_states):
            if s in mdp.terminal_states:
                next_v[s] = 0.0
                continue
            q_vals = [
                sum(prob * (r + mdp.gamma * values[ns]) for prob, ns, r in mdp.transitions[(s, a)])
                for a in range(mdp.n_actions)
            ]
            next_v[s] = max(q_vals)
            residual = max(residual, abs(next_v[s] - values[s]))
        values = next_v
        if residual < tol:
            break
    policy = [0] * mdp.n_states
    for s in range(mdp.n_states):
        if s in mdp.terminal_states:
            continue
        policy[s] = max(
            range(mdp.n_actions),
            key=lambda a: sum(
                prob * (r + mdp.gamma * values[ns]) for prob, ns, r in mdp.transitions[(s, a)]
            ),
        )
    return values, policy, residual


def _sample_transition(
    outcomes: Sequence[tuple[float, int, float]],
    rng: random.Random,
) -> tuple[int, float]:
    u = rng.random()
    acc = 0.0
    for prob, ns, reward in outcomes:
        acc += prob
        if u <= acc:
            return ns, reward
    _, ns, reward = outcomes[-1]
    return ns, reward


def train_q_learning(
    mdp: TabularMDP,
    start_state: int = 0,
    episodes: int = 500,
    alpha: float = 0.1,
    eps: float = 0.15,
    max_steps_per_ep: int = 100,
    seed: int = 0,
) -> list[list[float]]:
    """Tabular epsilon-greedy Q-learning over a finite MDP."""
    rng = random.Random(seed)
    q = [[0.0] * mdp.n_actions for _ in range(mdp.n_states)]
    for _ in range(episodes):
        state = start_state
        for _step in range(max_steps_per_ep):
            if state in mdp.terminal_states:
                break
            if rng.random() < eps:
                action = rng.randrange(mdp.n_actions)
            else:
                action = max(range(mdp.n_actions), key=lambda a: q[state][a])
            next_state, reward = _sample_transition(mdp.transitions[(state, action)], rng)
            max_next = 0.0 if next_state in mdp.terminal_states else max(q[next_state])
            q[state][action] = q_learning_update(q[state][action], reward, max_next, alpha, mdp.gamma)
            state = next_state
    return q
