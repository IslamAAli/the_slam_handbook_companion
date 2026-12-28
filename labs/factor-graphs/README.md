[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/IslamAAli/the_slam_handbook_companion/blob/main/labs/factor-graphs/factor_graph_lab.ipynb)

# Factor Graphs Lab — SLAM Handbook Chapter 1

Companion lab for Episode 2, “Factor Graphs for SLAM: The Map Behind the Map.”

The lab builds a small 2D pose graph, optimizes it with Gauss-Newton, injects one bad loop closure, and then reads the factor residuals to see what the graph believes.

## Run it

```bash
cd ~/workspace/slam-handbook-labs/factor-graphs
python3 factor_graph_lab.py
```

Requirements: Python 3, NumPy, Matplotlib.

Outputs:

- `outputs/trajectories.png` — ground truth, odometry drift, clean graph, outlier damage, robust weighting, and outlier rejection.
- `outputs/factor_residuals.png` — per-factor chi-square residuals for the outlier case.

## What the script does

1. Generates a closed-loop ground-truth trajectory.
2. Creates noisy odometry factors with a small heading bias, so dead reckoning drifts.
3. Adds a prior factor on the first pose and a loop-closure factor from the last pose back to the first.
4. Optimizes the clean graph with damped Gauss-Newton.
5. Corrupts the loop closure to create one outlier factor.
6. Re-optimizes with plain least squares, then with Huber robust weighting.
7. Identifies the worst factor by chi-square residual, removes it, and re-optimizes.

## Verified run

Default run (`--seed 7`, `--outlier-scale 1.0`):

- Initial odometry RMSE: 0.550 m
- Clean graph RMSE: 0.205 m
- Outlier, plain least squares RMSE: 2.088 m
- Outlier, robust Huber RMSE: 1.387 m
- Outlier rejected RMSE: 0.550 m

The important diagnostic is in the residuals. With plain least squares, the optimizer bends the trajectory to partially satisfy the bad loop closure, so the bad factor’s chi-square is only 9.9. With robust weighting, the bad loop closure stands out at chi-square 79.4, while ordinary odometry factors stay near 1.5–1.6. That is the practical lesson: residuals are not just diagnostics after the fact; they tell you which piece of evidence the estimator is struggling to believe.

## Exercises

1. Change `--seed` and check whether the bad loop closure is still the top residual.
2. Increase `--outlier-scale` to 2.0. When does plain least squares stop hiding the outlier by bending the trajectory?
3. Remove the loop closure entirely. Why does the rejected-outlier result fall back to odometry-level RMSE instead of clean-graph RMSE?
4. Change the Huber delta in `optimize()` from 1.5 to 3.0 and 0.75. Which value exposes the outlier best without damaging the clean factors?
5. Add a landmark variable and bearing/range factors. Which new residuals would you inspect first if the map warped?

## Takeaway

A factor graph is not just a diagram of a SLAM system. It is the estimator’s evidence ledger: variables are what can move, factors are what the system believes, and residuals show where that belief is under strain.
