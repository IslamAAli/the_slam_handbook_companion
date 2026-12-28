#!/usr/bin/env python3
"""Factor Graphs lab for SLAM Handbook Chapter 1.

Build a 2D pose graph, optimize it with Gauss-Newton, inject one bad loop
closure, then read factor residuals to see what the graph believes.

Run:
    python3 factor_graph_lab.py

Outputs are written to ./outputs next to this file.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def wrap_angle(angle: float) -> float:
    return (angle + np.pi) % (2.0 * np.pi) - np.pi


def relative_pose(pi: np.ndarray, pj: np.ndarray) -> np.ndarray:
    """Return pj expressed in pi's frame: [dx, dy, dtheta]."""
    d = pj[:2] - pi[:2]
    c = np.cos(pi[2])
    s = np.sin(pi[2])
    # R_i^T d
    return np.array([c * d[0] + s * d[1], -s * d[0] + c * d[1], wrap_angle(pj[2] - pi[2])])


def compose_pose(p: np.ndarray, delta: np.ndarray) -> np.ndarray:
    c = np.cos(p[2])
    s = np.sin(p[2])
    step = np.array([c * delta[0] - s * delta[1], s * delta[0] + c * delta[1]])
    return np.array([p[0] + step[0], p[1] + step[1], wrap_angle(p[2] + delta[2])])


@dataclass
class Factor:
    kind: str  # "prior" or "between"
    i: int
    j: int  # for prior, j == i
    measurement: np.ndarray
    sigma: np.ndarray
    label: str


def factor_residual(state: np.ndarray, factor: Factor) -> np.ndarray:
    poses = state.reshape(-1, 3)
    if factor.kind == "prior":
        raw = poses[factor.i] - factor.measurement
    else:
        raw = relative_pose(poses[factor.i], poses[factor.j]) - factor.measurement
    raw[2] = wrap_angle(raw[2])
    return raw / factor.sigma


def residual_vector(state: np.ndarray, factors: list[Factor]) -> tuple[np.ndarray, list[slice]]:
    blocks = []
    slices = []
    start = 0
    for factor in factors:
        r = factor_residual(state, factor)
        blocks.append(r)
        slices.append(slice(start, start + len(r)))
        start += len(r)
    return np.concatenate(blocks), slices


def numeric_jacobian(state: np.ndarray, factors: list[Factor], r0: np.ndarray) -> np.ndarray:
    jac = np.zeros((len(r0), len(state)))
    eps = 1e-6
    for k in range(len(state)):
        perturbed = state.copy()
        perturbed[k] += eps
        rk, _ = residual_vector(perturbed, factors)
        jac[:, k] = (rk - r0) / eps
    return jac


def huber_cost_from_blocks(r: np.ndarray, slices: list[slice], delta: float) -> float:
    cost = 0.0
    for sl in slices:
        norm = np.linalg.norm(r[sl])
        if norm <= delta:
            cost += 0.5 * norm * norm
        else:
            cost += delta * (norm - 0.5 * delta)
    return cost


def plain_cost(r: np.ndarray) -> float:
    return 0.5 * float(r @ r)


def apply_robust_weights(r: np.ndarray, jac: np.ndarray, slices: list[slice], delta: float):
    rw = r.copy()
    jw = jac.copy()
    for sl in slices:
        norm = np.linalg.norm(r[sl])
        weight = 1.0 if norm <= delta else delta / max(norm, 1e-12)
        scale = np.sqrt(weight)
        rw[sl] *= scale
        jw[sl, :] *= scale
    return rw, jw


def optimize(
    state0: np.ndarray,
    factors: list[Factor],
    robust: bool = False,
    huber_delta: float = 1.5,
    max_iters: int = 60,
) -> tuple[np.ndarray, list[float]]:
    state = state0.copy()
    damping = 1e-3
    history: list[float] = []

    def current_cost(s: np.ndarray) -> float:
        r, slices = residual_vector(s, factors)
        return huber_cost_from_blocks(r, slices, huber_delta) if robust else plain_cost(r)

    cost = current_cost(state)
    history.append(cost)

    for _ in range(max_iters):
        r, slices = residual_vector(state, factors)
        jac = numeric_jacobian(state, factors, r)
        if robust:
            r, jac = apply_robust_weights(r, jac, slices, huber_delta)

        normal = jac.T @ jac + damping * np.eye(len(state))
        grad = jac.T @ r
        try:
            step = np.linalg.solve(normal, -grad)
        except np.linalg.LinAlgError:
            step = np.linalg.lstsq(normal, -grad, rcond=None)[0]

        candidate = state + step
        candidate[2::3] = np.array([wrap_angle(a) for a in candidate[2::3]])
        candidate_cost = current_cost(candidate)

        if candidate_cost < cost:
            state = candidate
            improvement = cost - candidate_cost
            cost = candidate_cost
            history.append(cost)
            damping = max(damping * 0.5, 1e-9)
            if improvement < 1e-10 or np.linalg.norm(step) < 1e-9:
                break
        else:
            damping *= 5.0
            if damping > 1e9:
                break

    return state, history


def make_ground_truth(n_poses: int = 30, radius: float = 7.0) -> np.ndarray:
    angles = np.linspace(0.0, 2.0 * np.pi, n_poses, endpoint=False)
    poses = []
    for a in angles:
        # A slightly non-circular loop makes the plot easier to read.
        r = radius + 0.7 * np.sin(2.0 * a)
        x = r * np.cos(a)
        y = r * np.sin(a)
        theta = wrap_angle(a + np.pi / 2.0)
        poses.append([x, y, theta])
    return np.array(poses)


def build_problem(seed: int = 7, outlier_scale: float = 1.0):
    rng = np.random.default_rng(seed)
    gt = make_ground_truth()
    n = len(gt)

    odom_sigma = np.array([0.05, 0.05, 0.010])
    loop_sigma = np.array([0.08, 0.08, 0.020])
    prior_sigma = np.array([0.02, 0.02, 0.005])

    factors: list[Factor] = [
        Factor("prior", 0, 0, gt[0].copy(), prior_sigma, "prior pose 0")
    ]

    odom_measurements = []
    for i in range(n - 1):
        true_rel = relative_pose(gt[i], gt[i + 1])
        noise = rng.normal(0.0, odom_sigma)
        # A small systematic heading bias creates visible drift before loop closure.
        noise[2] += 0.004
        meas = true_rel + noise
        meas[2] = wrap_angle(meas[2])
        odom_measurements.append(meas)
        factors.append(Factor("between", i, i + 1, meas, odom_sigma, f"odometry {i}->{i+1}"))

    loop_true = relative_pose(gt[-1], gt[0])
    loop_meas = loop_true + rng.normal(0.0, loop_sigma)
    loop_meas[2] = wrap_angle(loop_meas[2])

    clean_factors = factors + [
        Factor("between", n - 1, 0, loop_meas, loop_sigma, f"loop closure {n-1}->0")
    ]

    outlier_meas = loop_meas + outlier_scale * np.array([1.20, -0.80, 0.35])
    outlier_meas[2] = wrap_angle(outlier_meas[2])
    outlier_factors = factors + [
        Factor("between", n - 1, 0, outlier_meas, loop_sigma, f"loop closure {n-1}->0 (outlier)")
    ]

    initial = [gt[0].copy()]
    for meas in odom_measurements:
        initial.append(compose_pose(initial[-1], meas))
    initial_state = np.array(initial).reshape(-1)

    return gt, initial_state, clean_factors, outlier_factors


def position_rmse(state: np.ndarray, gt: np.ndarray) -> float:
    poses = state.reshape(-1, 3)
    err = poses[:, :2] - gt[:, :2]
    return float(np.sqrt(np.mean(np.sum(err * err, axis=1))))


def factor_chi2(state: np.ndarray, factors: list[Factor]) -> list[tuple[str, float]]:
    rows = []
    for factor in factors:
        r = factor_residual(state, factor)
        rows.append((factor.label, float(r @ r)))
    return sorted(rows, key=lambda x: x[1], reverse=True)


def plot_trajectories(gt, states: dict[str, np.ndarray], out_dir: Path) -> Path:
    plt.figure(figsize=(8, 8))
    plt.plot(gt[:, 0], gt[:, 1], "k-", linewidth=2, label="ground truth")
    styles = {
        "initial odometry": ("--", "tab:gray"),
        "clean graph": ("-", "tab:green"),
        "outlier, plain": ("-", "tab:red"),
        "outlier, robust": ("-", "tab:blue"),
        "outlier rejected": ("-", "tab:purple"),
    }
    for name, state in states.items():
        poses = state.reshape(-1, 3)
        ls, color = styles.get(name, ("-", None))
        plt.plot(poses[:, 0], poses[:, 1], ls, color=color, linewidth=1.6, label=name)
        plt.scatter(poses[0, 0], poses[0, 1], s=25, color=color)
    plt.axis("equal")
    plt.grid(True, alpha=0.25)
    plt.xlabel("x [m]")
    plt.ylabel("y [m]")
    plt.title("Pose graph trajectories: clean vs outlier vs robust")
    plt.legend(loc="best")
    path = out_dir / "trajectories.png"
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def plot_residuals(plain_state, robust_state, factors, out_dir: Path) -> Path:
    labels = [f.label for f in factors]
    plain = dict(factor_chi2(plain_state, factors))
    robust = dict(factor_chi2(robust_state, factors))
    x = np.arange(len(labels))
    plt.figure(figsize=(12, 5))
    plt.bar(x - 0.2, [plain[l] for l in labels], width=0.4, label="outlier, plain")
    plt.bar(x + 0.2, [robust[l] for l in labels], width=0.4, label="outlier, robust")
    plt.yscale("log")
    plt.ylabel("factor chi-square (log scale)")
    plt.xlabel("factor index")
    plt.title("Residuals reveal the bad loop closure")
    plt.grid(True, axis="y", alpha=0.25)
    plt.legend()
    path = out_dir / "factor_residuals.png"
    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Factor Graphs SLAM lab")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--outlier-scale", type=float, default=1.0)
    parser.add_argument("--no-plots", action="store_true")
    args = parser.parse_args()

    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    gt, initial, clean_factors, outlier_factors = build_problem(args.seed, args.outlier_scale)

    clean_state, clean_hist = optimize(initial, clean_factors, robust=False)
    outlier_plain_state, outlier_plain_hist = optimize(initial, outlier_factors, robust=False)
    outlier_robust_state, outlier_robust_hist = optimize(initial, outlier_factors, robust=True)

    worst_label, worst_chi2 = factor_chi2(outlier_robust_state, outlier_factors)[0]
    rejected_factors = [f for f in outlier_factors if f.label != worst_label]
    rejected_state, rejected_hist = optimize(outlier_robust_state, rejected_factors, robust=False)

    print("Factor Graphs lab results")
    print(f"initial odometry RMSE: {position_rmse(initial, gt):.3f} m")
    print(f"clean graph RMSE:      {position_rmse(clean_state, gt):.3f} m  (iterations: {len(clean_hist)-1})")
    print(f"outlier plain RMSE:    {position_rmse(outlier_plain_state, gt):.3f} m  (iterations: {len(outlier_plain_hist)-1})")
    print(f"outlier robust RMSE:   {position_rmse(outlier_robust_state, gt):.3f} m  (iterations: {len(outlier_robust_hist)-1})")
    print(f"outlier rejected RMSE: {position_rmse(rejected_state, gt):.3f} m  (removed: {worst_label}, chi2={worst_chi2:.1f})")

    print("\nTop residuals with the outlier, plain least squares:")
    for label, chi2 in factor_chi2(outlier_plain_state, outlier_factors)[:5]:
        print(f"  {label}: chi2={chi2:.1f}")

    print("\nTop residuals with the outlier, robust Huber weighting:")
    for label, chi2 in factor_chi2(outlier_robust_state, outlier_factors)[:5]:
        print(f"  {label}: chi2={chi2:.1f}")

    if not args.no_plots:
        states = {
            "initial odometry": initial,
            "clean graph": clean_state,
            "outlier, plain": outlier_plain_state,
            "outlier, robust": outlier_robust_state,
            "outlier rejected": rejected_state,
        }
        traj_path = plot_trajectories(gt, states, out_dir)
        resid_path = plot_residuals(outlier_plain_state, outlier_robust_state, outlier_factors, out_dir)
        print(f"\nWrote {traj_path}")
        print(f"Wrote {resid_path}")


if __name__ == "__main__":
    main()
