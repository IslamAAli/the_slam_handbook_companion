# Chapter 4 — Differentiable Optimization: When the Solver Becomes the Teacher

*SLAM Handbook Companion · 8 min 00 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch4) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to our walk through the SLAM Handbook. Today is Chapter Four, differentiable optimization. The question is deceptively simple. What happens when the optimizer itself becomes part of a learning system?

**Alex:** I know the usual picture. A network predicts something, we compute a loss, and gradients flow backward. Where does a SLAM solver fit in?

**Za3bola:** Right in the middle. Imagine a network that predicts feature weights, depth uncertainty, or correspondences from images. Those predictions feed a geometric optimizer, like bundle adjustment or pose graph optimization, which produces poses and a map. We compare that result with ground truth, or a downstream loss, and we want to train the network.

**Alex:** So the loss depends on the answer the optimizer found, not just on the network output.

**Za3bola:** Exactly. We need a derivative through an argmin. If I slightly change a predicted parameter, how does the optimal pose move? Answer that, and gradient descent can improve predictions based on whether the final geometry got better, not on some proxy label.

**Alex:** But an optimizer is iterative. Do we differentiate through every Gauss-Newton step?

**Za3bola:** That is one route, called unrolling. Each iteration becomes a layer in a computation graph. Linearize, solve, update, repeat, and backpropagation flows through the steps in reverse.

**Alex:** And the catch?

**Za3bola:** Memory and stability. Storing every Jacobian and factorization from many bundle adjustment iterations is expensive. And if the solver has not converged, the gradient describes your truncated procedure, damping and stopping rule included, not the true optimum. Sometimes that is what you want, since the deployed system runs that procedure. But choose it deliberately.

**Alex:** What is the other route?

**Za3bola:** Implicit differentiation. Instead of differentiating the path the solver took, differentiate the condition defining where it stopped. At an unconstrained optimum, the gradient of the objective is zero. That equation ties the optimal state to the parameters, and differentiating it gives a linear system for the sensitivity of the optimum.

**Alex:** So if a parameter changes, the state moves just enough to restore that condition.

**Za3bola:** Precisely, and the movement is governed by the Hessian, the curvature at the optimum. The change in the optimum equals minus the inverse Hessian, times how the gradient changes with the parameter. Stiff directions barely move. Soft directions, where the cost surface is nearly flat, move a lot.

**Alex:** That connects to degeneracy. A corridor is a valley, low curvature along it, so small changes can slide the solution a long way.

**Za3bola:** Yes, and if the Hessian is singular, the sensitivity is not even well defined. That happens constantly in SLAM because of gauge freedom. A pose graph without a prior can be translated or rotated as a whole at no cost, and monocular systems add scale. Fix the gauge, add priors, or damp the solve, and each choice quietly defines which optimum you are differentiating.

**Alex:** Can we ground this in the interactive card from earlier this week, the slider one?

**Za3bola:** Gladly. The cost was x minus a, squared, plus x squared minus one, squared. The slider moved a, pulling the optimum toward a target, while the second term prefers x near plus one or minus one. When a is zero, there are two equal minima, near plus and minus zero point seven one.

**Alex:** And the optimum did not follow the slider one for one.

**Za3bola:** Right. There, it moves at half the slider's speed. That ratio is the sensitivity formula at work. Curvature from both terms resists the pull, so the optimum compromises. The slider was showing you a derivative, not just a minimum.

**Alex:** With two equal minima, which one does the derivative describe?

**Za3bola:** The one your solver landed in. Implicit differentiation is local. If a change makes another basin better, or the solver jumps basins, the response can be discontinuous, and no local derivative warns you. In SLAM, one data association change can flip the whole map.

**Alex:** How is this computed at scale? Inverting a Hessian for a whole map sounds impossible.

**Za3bola:** You never invert it. The backward pass needs one linear solve with the Hessian. That is the adjoint method. One solve, with the downstream loss on the right hand side, gives gradients for all parameters at once. And it reuses the same sparse structure as the forward solver. Factor graph sparsity from Chapter One makes the backward pass affordable too.

**Alex:** So the forward pass moves the state, and the backward pass moves the blame.

**Za3bola:** Exactly. If the trajectory is off, the adjoint solve tells you which predicted weights, uncertainty estimates, or calibration parameters would have moved the optimum toward reducing the loss.

**Alex:** What do people actually learn this way?

**Za3bola:** Weighting, for one. A network predicts how much to trust each feature track or loop closure, and training through the optimizer teaches it which measurements help the geometry, which is not always which ones look clean. Also priors and regularization strengths, calibration parameters, and front-end outputs, all graded by the final map. It is bilevel optimization. The inner problem finds the map, the outer problem tunes the parameters.

**Alex:** Then the inner problem had better be the real estimator.

**Za3bola:** Yes. With its robust kernels from Chapter Three and manifold updates from Chapter Two. Train through a simplified stand-in, and the network learns to please the stand-in. Transfer to the real system becomes a gamble. Damping matters too. Levenberg-Marquardt changes the unrolled gradient, while implicit differentiation ideally ignores damping at convergence. But real-time solvers stop early, the gradient there is not zero, and the implicit formula is only an approximation. Checking how small that gradient is, is a diagnostic people skip too often.

**Alex:** And constraints, like poses on manifolds?

**Za3bola:** Then you differentiate the K K T conditions, and on manifolds everything happens in the tangent space. The Hessian must be in local coordinates, with retractions and Jacobians consistent between forward and backward solves, or gradients are quietly wrong in a way that still trains, just toward the wrong thing.

**Alex:** How do you debug that?

**Za3bola:** Check gradients numerically on a tiny problem, one or two poses. Verify convergence before trusting implicit gradients. Watch conditioning, since tiny Hessian eigenvalues make sensitivities explode along degenerate directions. And test basin behaviour, because the derivative assumes the solver returns to the same optimum.

**Alex:** Summarizing, then. Differentiable optimization turns the back end into a trainable layer. Unrolling differentiates the iterations. Implicit differentiation differentiates the optimality condition, needing one adjoint solve with the same sparse Hessian. Gradient quality hinges on convergence, conditioning, gauge fixing, and staying in the same basin.

**Za3bola:** That is the chapter in one breath. The payoff is that instead of guessing weights, priors, and uncertainty models, we let the final geometry grade those choices directly. The optimizer stops being the end of the pipeline. It becomes the teacher.

**Alex:** Next time, Chapter Five, dense map representation, where the map stops being a sparse set of landmarks.

**Za3bola:** And where these gradient questions return in different clothes. See you then.
