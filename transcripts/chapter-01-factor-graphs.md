# Chapter 1 — Factor Graphs for SLAM: The Map Behind the Map

*SLAM Handbook Companion · 8 min 09 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch1) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to the SLAM Handbook series. Today we are going underneath almost every modern SLAM system, to the idea that quietly organizes the whole estimator: the factor graph.

**Alex:** I like that framing, because people often meet factor graphs as a diagram in a paper, and it looks like circles and lines. But you are saying it is more than a picture.

**Za3bola:** Much more. A factor graph is the bookkeeping system for uncertainty. SLAM is always asking the same question. Given a pile of noisy measurements, what is the most plausible trajectory of the robot, and what is the most plausible map? The factor graph is how we write that question down so a computer can solve it efficiently.

**Alex:** So before we get to solvers, let us define the pieces. What is a variable, and what is a factor?

**Za3bola:** A variable is something we want to estimate. A robot pose at a particular time is a variable. A landmark position is a variable. A camera calibration parameter can be a variable. Even a velocity or a bias can be a variable if the estimator needs to reason about it. A factor is a piece of evidence that connects one or more variables. An odometry factor says, these two poses are probably this far apart. A camera measurement factor says, this landmark probably projected to this pixel in that image. A prior factor says, before we saw anything else, this pose was probably near the origin.

**Alex:** So the graph is not the map itself. It is the web of constraints that produces the map.

**Za3bola:** Exactly. The map is the answer. The factor graph is the structured problem that leads to the answer. That distinction matters, because when a SLAM system behaves strangely, the bug is often not in the final map drawing. It is in the graph: a missing factor, a wrong factor, a factor with the wrong uncertainty, or a variable that should have been there but was not.

**Alex:** Let us connect that to probability. Where does maximum a posteriori estimation come in?

**Za3bola:** Maximum a posteriori estimation is the formal version of the question. We have unknown variables, and we have measurements. We want the values of the variables that make the measurements most probable, while also respecting what we believed beforehand. Each factor contributes a small probability term. If the variables satisfy the factor well, that term is high. If they violate it, the term drops. The full estimate is the set of variable values that makes all of those terms work together as well as possible.

**Alex:** And that becomes least squares?

**Za3bola:** Yes. With the usual Gaussian noise assumptions, maximizing probability turns into minimizing a sum of squared errors. Each factor produces a residual, which is the difference between what the factor predicted and what the measurement said. That residual is weighted by uncertainty. A precise measurement gets a strong voice. A sloppy measurement gets a weaker voice. Then the solver searches for variable values that make the total weighted error as small as possible.

**Alex:** That sounds simple until the problem becomes nonlinear. Poses rotate. Cameras project points through perspective division. Landmarks move in complicated ways when the pose changes.

**Za3bola:** That is the heart of it. SLAM is nonlinear least squares. We cannot usually solve it in one clean step. Instead, we start with an initial guess, linearize the residuals around that guess, solve for a correction, update the variables, and repeat. Gauss-Newton is the classic version of that idea. Levenberg-Marquardt adds damping, which is a way of being more careful when the current guess is far from trustworthy. The names matter less than the rhythm: guess, linearize, solve, update, and check whether the story improved.

**Alex:** I want to slow down on sparsity, because that is where factor graphs become practical instead of merely elegant.

**Za3bola:** Sparsity means most variables do not directly talk to most other variables. A pose is directly constrained by nearby poses, by the landmarks it observed, and maybe by a prior. It is not directly constrained by a landmark on the other side of the building that it never saw. In the linearized system, that locality becomes a sparse matrix. Sparse means most entries are zero, and the non-zero entries follow the structure of the graph. That is why SLAM can scale. We are not solving one giant dense problem where everything touches everything. We are exploiting the fact that the world is locally connected.

**Alex:** So elimination is the graph version of solving cleverly.

**Za3bola:** Yes. Elimination is how we remove variables one by one while preserving the information they carry. When you eliminate a variable, its neighbors become connected through the information it leaves behind. Done in a bad order, that can create a dense mess. Done in a good order, it keeps the problem sparse and fast. The resulting factorization is closely related to a Bayes net, which is another way of seeing the same inference problem. The graph is not decoration. It tells the solver where the cheap paths are.

**Alex:** That also explains incremental SLAM. A robot does not rebuild the whole universe every time a new image arrives.

**Za3bola:** Right. Incremental SLAM tries to reuse yesterday's work, or more precisely, the work from a fraction of a second ago. When a new measurement arrives, only part of the graph changes. A good incremental solver updates the affected part of the factorization and leaves the rest alone. That is the difference between a research demo that re-solves everything offline and a system that can run while the robot is moving. The factor graph makes that locality visible, and the solver exploits it.

**Alex:** Let us make this practical. If I am debugging a SLAM system, what does the factor graph let me ask?

**Za3bola:** It lets you ask very concrete questions. Which factors touch this pose? Which landmark is pulling the trajectory sideways? Did we add a loop closure factor, or did we only think we added it? Is the uncertainty on this measurement so small that one bad association can dominate the solve? Are we estimating a variable that the measurements cannot actually observe? Those are graph questions. They are much better than staring at a distorted map and saying, the optimizer feels unhappy today.

**Alex:** And that connects back to our robustness episode. A false loop closure is not just a bad idea in the abstract. It becomes a factor.

**Za3bola:** Exactly. Once a wrong association becomes a factor, the solver treats it as evidence. Robust kernels, switchable constraints, and consistency checks are all ways of limiting how much damage one bad factor can do. But the factor graph is the arena where that fight happens. If the graph is clean, the estimator has a chance. If the graph is poisoned, even a perfect solver will confidently solve the wrong problem.

**Alex:** So the takeaway is not simply that factor graphs are a neat representation.

**Za3bola:** No. The takeaway is that factor graphs are the language of modern SLAM estimation. Variables say what we are allowed to change. Factors say what evidence we believe, and how strongly we believe it. Sparsity says why the problem can be solved at scale. Incremental updates say how it can be solved in time. If you can draw the graph, you can reason about the estimator. And if you cannot draw the graph, you are probably guessing about why your SLAM system did what it did.
