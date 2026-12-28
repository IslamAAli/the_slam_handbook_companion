# Chapter 2 — State Variables That Bend: Manifolds and Continuous Time

*SLAM Handbook Companion · 7 min 57 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch2) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to the SLAM Handbook series. Today we are on chapter two, advanced state variable representations. If factor graphs gave us the grammar of estimation, this chapter asks a quieter question: what kind of objects are we actually estimating?

**Alex:** That sounds abstract, but I suspect it becomes practical very quickly. Why can we not treat a robot pose as just a list of numbers and let the optimizer push those numbers around?

**Za3bola:** Because a pose is not an unconstrained list. A three dimensional rotation can be stored with nine matrix entries, but it only has three degrees of freedom. The entries must stay orthonormal, and the determinant must stay positive one. If we add two valid rotation matrices entry by entry, the result is usually not a rotation at all. The allowed answers live on a curved set, not in a flat vector space.

**Alex:** So the manifold is the shape of the allowed answers.

**Za3bola:** Exactly. A manifold is a space that looks flat if you zoom in far enough, but globally it can curve, wrap, or constrain motion. Rotations live on the special orthogonal group. Poses, which combine rotation and translation, live on the special Euclidean group. Those names sound heavy, but the practical point is simple: composition is natural, while naive addition is not.

**Alex:** Where do Lie groups and Lie algebras enter the story?

**Za3bola:** A Lie group is a group with smooth structure. For SLAM, the useful part is that rotations and poses can be composed and inverted while staying valid. The Lie algebra is the flat tangent space at the identity. It describes small motions with ordinary vectors. The exponential map turns one of those small motions into a valid rotation or pose, and the logarithm map brings a group element back into local coordinates.

**Alex:** So the algebra is where we do the local arithmetic, and the group is where the estimate has to live.

**Za3bola:** That is the right picture. During optimization, we keep the current pose on the manifold. Then we describe a small correction in the tangent space. The measurement model is linearized with respect to that correction, so the inner problem looks like ordinary least squares. After solving for the correction, we compose it back onto the pose. That last step is often called a retraction, because it pulls the flat update back onto the curved space.

**Alex:** Does uncertainty need the same treatment?

**Za3bola:** Yes. A covariance for a pose should describe spread in the local tangent coordinates around a mean pose. We do not add random noise directly to a rotation matrix, because that would break the rotation constraints. Instead, we compose a small random motion with the mean. The frame and side of that perturbation matter. Adjoints and Jacobians are the tools that translate small motions between frames, and between group and algebra descriptions, without changing the physical meaning.

**Alex:** That covers the geometry of the state. The chapter also changes how we think about time. Why are discrete poses not enough?

**Za3bola:** Because real sensors do not politely measure at the same instants. A rolling shutter camera exposes different rows at different times. A spinning lidar gathers points while the platform is moving. An inertial sensor may arrive much faster than a camera. If the estimator only has poses at a few chosen times, it may assign a measurement to the wrong instant and bake motion distortion into the map.

**Alex:** Continuous time trajectories separate those choices.

**Za3bola:** They do. A continuous trajectory lets us ask for the pose at the exact timestamp of a measurement, even if that timestamp is not one of the estimation variables. It also lets us query the trajectory later at times that matter to a controller, a planner, or a visualization tool. Measurement times, estimation times, and query times no longer have to be the same list.

**Alex:** Let us start with splines.

**Za3bola:** A spline represents the trajectory with basis functions and control values. At any instant, only a few basis functions are active, so a measurement depends on a small set of nearby control poses. That local support is why the factor graph can remain sparse. Splines also give derivatives naturally, which matters when a sensor depends on velocity or angular velocity, not only on pose.

**Alex:** And the design choice is how flexible the spline should be.

**Za3bola:** Yes. If the knots are too sparse, the trajectory is over smoothed and real motion is squeezed out. If the knots are too dense, the model can chase noise. The representation has a capacity, and that capacity has to match the motion and the sensing rate.

**Alex:** Gaussian processes approach the same problem from a different direction.

**Za3bola:** A Gaussian process treats the trajectory as a random function with a motion prior. In the sparse forms used for SLAM, that prior often comes from a stochastic differential equation, such as a constant velocity model driven by noise. The kernel describes how states at nearby times should resemble each other. With a Markov motion model, the resulting prior factors connect neighbouring states, so the graph stays sparse while the trajectory remains smooth.

**Alex:** That also gives interpolation with uncertainty, not just a smooth curve.

**Za3bola:** Right. After estimation, we can interpolate the mean trajectory and its covariance at a new time. The control points do not need to sit at every measurement time. They need to be dense enough to capture the motion, while the prior regularizes the gaps. That is a different balance from a spline, where the basis and knot placement carry more of the burden.

**Alex:** The chapter then combines the two halves: continuous time on Lie groups.

**Za3bola:** That combination is where the representation becomes fully modern. A spline on poses cannot simply average transformation matrices. Instead, cumulative formulations compose relative motions between control poses, using the group operation and local algebra increments. A Gaussian process on poses also works through local increments, so the motion prior respects the geometry. In both cases, a measurement at one instant depends on the bracketing control states, and the derivative is chained through the interpolation.

**Alex:** What should a practitioner check when this machinery misbehaves?

**Za3bola:** Check the perturbation convention first. Was the correction applied on the left or the right, in the body frame or the world frame? Check whether the covariance is expressed in the same frame as the update. Then check time: knot spacing, motion prior strength, timestamp offsets, and whether the trajectory can represent the fastest real motion in the data. Many failures that look like optimizer failures are representation mismatches.

**Alex:** So the takeaway is not that advanced representations are mathematical decoration.

**Za3bola:** No. The takeaway is that representation is part of the estimator. Manifolds keep rotations and poses valid while we optimize. Lie algebras give us local coordinates for corrections and uncertainty. Continuous time models let measurements keep their true timestamps without forcing a variable at every instant. Put together, they let the factor graph stay sparse while the state respects geometry and time. If the representation is wrong, the solver can be excellent and still estimate the wrong thing.
