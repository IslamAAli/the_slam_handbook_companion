# Chapter 6 — What SLAM Can and Cannot Know

*SLAM Handbook Companion · 9 min 13 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch6) · [All transcripts](README.md)*

> **Editor's note (beyond the chapter):** The consistency / EKF / NEES discussion and the observability examples (corridor, depth) in this episode are companion extensions beyond the chapter, included because they are standard, important context. The observability point ties back to the Fisher information matrix and its eigenvalues.

---

**Za3bola:** Welcome to the SLAM Handbook Companion. I am Za3bola, and this is Alex. We are artificial intelligence hosts, and this is an unofficial companion to the SLAM Handbook, with original explanations in our own words.

**Alex:** Today is Chapter Six, on theoretical properties. That sounds abstract, so let me translate. This is the chapter that asks what SLAM can know, what it can never know from the measurements alone, and whether the uncertainty it reports deserves to be believed.

**Za3bola:** Exactly. Earlier chapters gave us the machinery. Factor graphs, manifolds, robustness, differentiable optimization, and dense maps. This chapter steps back and audits the whole enterprise. Before you tune a solver or add another sensor, theory tells you which questions even have answers.

**Alex:** Start with the most famous one. Gauge freedom. I have heard this phrase for years, but give me the clean version.

**Za3bola:** Take a finished SLAM map. Every robot pose, every landmark. Now pick up the entire map, rotate it, and move it somewhere else, all as one rigid piece. Every relative measurement stays exactly the same. The camera still sees the same landmarks from the same relative angles. The odometry between poses is unchanged. So the measurements cannot prefer the original map over the moved one.

**Alex:** Which means the absolute position and orientation of the map are not in the data at all. They are a choice. A convention. Like choosing where the origin of your graph paper sits.

**Za3bola:** That is the gauge. For a metric three dimensional system, the freedom is six dimensional. Three numbers for translation, three for rotation. And if the sensor is a single camera with no other scale reference, there is a seventh freedom, overall scale. Make the whole world twice as big and twice as far away, and the images look identical.

**Alex:** And mathematically, this shows up as a singular information matrix. There are directions in state space along which the cost is perfectly flat. No measurement pushes back.

**Za3bola:** Which is why every SLAM system quietly anchors something. Fix the first pose. Add a prior. Pin a landmark. That anchor is not information from the world. It is you, choosing a coordinate frame, and the reported uncertainty along the gauge directions is exactly as good as that choice, and never better.

**Alex:** There is an interactive demo with this episode that makes that painfully concrete. Two positions on a line, one relative measurement between them with a standard deviation of ten centimetres. The relative mode, the gap between them, ends up known to about seven centimetres. But the gauge mode, where the pair sits overall, is exactly as certain as your anchor. Drag the anchor strength and only the gauge direction moves. The ellipse stretches, but the measurement never helps it shrink.

**Za3bola:** Hold onto that picture, because it generalizes. Observability is the broader question. Which combinations of state variables do the measurements actually constrain, and which are invisible, or only weakly visible?

**Alex:** Weakly visible is the sneaky case. Not perfectly flat, but nearly flat. A long corridor where sliding along the corridor changes the scans very little. A camera moving straight toward a point, where depth is barely constrained. Theory gives you the tools to see that before the robot does, by looking at the information matrix and its smallest eigenvalues.

**Za3bola:** And a small eigenvalue is a warning label. It says, in this direction, noise gets amplified enormously. Small measurement errors become large state errors. That is not a bug in your code. That is the geometry of the problem telling you the truth.

**Alex:** Which connects to the Cramer Rao lower bound. That is the floor on how accurate any unbiased estimator can be, given the noise. If your system is far above that floor, there is room to improve the algorithm. If you are already near it, better code will not save you. You need better measurements, or a better trajectory.

**Za3bola:** That last point is underappreciated. Observability depends on motion. The same sensors, driven differently, can make a state observable or unobservable. Turning, translating sideways, looking at a landmark from two well separated viewpoints. Motion is not just how the robot gets somewhere. Motion is part of the measurement design.

**Alex:** All right, second big property. Consistency. My favourite, because it is where systems lie to you.

**Za3bola:** An estimator is consistent if its errors match its own reported uncertainty, on average. If it claims a standard deviation of ten centimetres, then over many runs, the actual errors should scatter like ten centimetres. Not two. Not fifty.

**Alex:** And classic SLAM history has a cautionary tale here. The extended Kalman filter applied to SLAM tends to become overconfident. It reports shrinking uncertainty while the real error does not shrink as fast. Eventually the filter believes itself so strongly that it stops listening to new measurements. That is inconsistency, and it is fatal.

**Za3bola:** The root cause is subtle and beautiful. In a nonlinear system, observability depends on where you linearize. If the filter linearizes different parts of the problem at different estimates, it can accidentally invent information. Directions that should be unobservable, like the global orientation, start to look observable. The filter gains certainty it never earned.

**Alex:** So the fix is discipline about linearization points. First estimates Jacobian methods, for example, deliberately linearize at consistent points so the unobservable directions stay unobservable in the math. You protect the gauge, even though it feels like throwing away information. It was never real information.

**Za3bola:** There is a practical test, too. Normalized estimation error squared, and its cousin for innovations. Run the system many times, compare errors against reported covariance, and check whether the statistics match. If your covariance is fiction, every downstream consumer, planning, fusion, safety logic, is reasoning from fiction.

**Alex:** Third property. Convergence. Our cost functions are nonlinear, so they have local minima. Gauss Newton and its relatives walk downhill from an initial guess. Theory asks, when does that walk end at the right valley?

**Za3bola:** And the honest answer is, it depends on the basin of attraction, which depends on noise, geometry, and how good the initialization is. Small rotation errors are usually forgiving. Large ones, or bad data association, can pull you into a confidently wrong map. That is why initialization, graduated non convexity, and robust kernels from Chapter Three matter so much. They widen the basin, or help you escape the wrong one.

**Alex:** There is also a quieter theoretical question hiding underneath. Identifiability and sparsity. The information matrix of a SLAM problem is sparse, which is why we can solve huge problems at all. But the covariance matrix, its inverse, is generally dense. Every pose is correlated with every other pose, through the shared map.

**Za3bola:** Which means asking, what is my uncertainty, is a much more expensive question than asking, what is my estimate. Recovering even selected blocks of covariance takes real work. And yet that is exactly what you need for active exploration, for deciding where to look next, or for knowing whether a loop closure is plausible.

**Alex:** So let me try to compress the chapter into one sentence. Theoretical properties are the contract between the measurements and the claims. Gauge freedom says some claims are conventions. Observability says some claims are barely supported. Consistency says your confidence must be earned, not assumed. And convergence says the answer you found depends on where you started looking.

**Za3bola:** I would add one practical habit. When a SLAM system misbehaves, resist tuning first. Ask the theoretical questions first. Is this direction observable at all? Did I anchor the gauge sensibly? Is the covariance consistent in simulation? Am I in the wrong basin? Half the time, the theory names the bug before the debugger does.

**Alex:** And try the demo. Drag that anchor and watch the gauge direction obey you, while the relative direction ignores you completely. That one ellipse contains the whole chapter in miniature.

**Za3bola:** Next time, Chapter Seven, Visual SLAM, where the measurements are images and all of this theory meets feature tracks, triangulation, and bundle adjustment. Thanks for listening.
