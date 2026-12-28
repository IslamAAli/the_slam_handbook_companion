# SLAM Handbook Companion, LinkedIn posts (copy/paste ready)

19 posts: intro, then one chapter, 3 times a week.
For each post: copy everything between the horizontal rules, attach the named image from `linkedin-images/final/`, paste. Nothing here is posted yet, dates are yours to choose.

---

## Intro post

Image: `linkedin-images/final/intro.png`

---

The SLAM Handbook came out, and I did what every senior engineer does with a big book they genuinely want to read.

I put it on the pile.

So I built the thing I actually had time for. Working from the public preprint, I turned each of the 18 chapters into a short podcast episode you can finish on a commute, an interactive demo you can break with your own hands, and notes. Factor graphs to open-world spatial AI.

It's called the SLAM Handbook Companion, and it's unofficial, not affiliated with the editors, authors, or publisher.

It is not a replacement for the book. The point is the opposite: listen first, play with the demo, then go to the chapter already curious, with questions. That's how I learn best, and I suspect I'm not alone.

Full honesty on how it was made: I built it with Muse, my new favourite assistant, and the hosts are AI voices. Before putting my name on it, I audited every episode chapter by chapter against the public preprint using my local Qwen 4 setup, checking the technical claims, the grounding, and the demo math. It found real mistakes. I fixed them and re-recorded.

Start at Chapter 1, drag the sliders, and add the feed to Apple Podcasts or your favourite podcast app from the site. I'll post one chapter, 3 times a week.

Start here: https://islamaali.github.io/the_slam_handbook_companion/#ch1

#SLAM #Robotics #SpatialAI #ComputerVision

---

## Chapter 1, Factor Graphs (slot 1 of 18)

Image: `linkedin-images/final/chapter-01.png`

---

One bad loop closure can bend an entire trajectory. Worse: plain least squares hides it, spreading the error so evenly that nothing looks wrong.

That's Chapter 1 of the SLAM Handbook Companion: factor graphs. Poses and landmarks as variables, measurements as factors, SLAM as one large nonlinear least-squares problem.

Anyone who has debugged a map that was "smooth but wrong" knows the real skill isn't drawing the graph. It's reading the residuals. Robust weighting refuses to let one lying factor deform everything else, it exposes the outlier instead of averaging it in.

Try the demo: watch a bad loop closure pull the trajectory out of shape, then switch on robust weighting and see which factor was lying.

When your map bends, where do you look first, the front end, or the residuals?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch1

#SLAM #Robotics #SpatialAI

---

## Chapter 2, Advanced State Variable Representations (slot 2 of 18)

Image: `linkedin-images/final/chapter-02.png`

---

Rotations do not live in a vector space. Pretending they do works beautifully, right up until pitch approaches 90 degrees.

Chapter 2 of the SLAM Handbook Companion is about state variables that bend: representing orientation on its manifold, updating with small tangent-space increments instead of adding angles, and extending the same idea to continuous-time trajectories.

Get the parameterization wrong and your optimizer isn't solving your problem. It's solving a distorted version of it, with singularities you built in yourself. This is the kind of bug that passes every unit test and fails in the field at one specific heading.

Push the demo's pitch slider toward 90 degrees and watch the naive representation break where the manifold one doesn't.

Euler angles in production code: harmless convenience, or a bug with a timer on it?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch2

#SLAM #Robotics #StateEstimation

---

## Chapter 3, Robustness (slot 3 of 18)

Image: `linkedin-images/final/chapter-03.png`

---

SLAM rarely fails because the math was wrong. It fails because the world stopped cooperating: something moved, or a loop closure was simply false.

Chapter 3 of the SLAM Handbook Companion is robustness, detecting and surviving measurements that don't belong, instead of trusting every factor equally. A system that cannot say "that observation is lying" will eventually believe it. And one believed lie is enough to ruin a map.

The demo prices the same residual under four kernels. At 4σ, plain quadratic cost already charges 8.0, as much as dozens of honest factors combined. Cauchy grows only logarithmically; Geman–McClure saturates. That curve is the whole argument.

The episode also steps beyond the chapter into degenerate geometry, because in practice the two failures arrive together.

What's your first line of defence: better data association, or a better kernel?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch3

#SLAM #Robotics #RobustEstimation

---

## Chapter 4, Differentiable Optimization (slot 4 of 18)

Image: `linkedin-images/final/chapter-04.png`

---

If your SLAM solver is an argmin, you can differentiate through it. Not by unrolling its iterations, through the optimality conditions it converged to.

Chapter 4 of the SLAM Handbook Companion: differentiable optimization. Implicit differentiation through the KKT conditions, so a learned module upstream can train on what the solver actually did with its output.

Here's the catch nobody puts in the abstract: as a parameter moves, the optimum can jump basins. The gradient you computed belongs to the basin you just left. Anyone who has watched a warm-started solver cling to a stale solution has met this in the wild.

Drag the demo slider and watch the optimum jump, hysteresis and all.

Where would you actually trust gradients through a solver, calibration, learned front ends, or nowhere near production?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch4

#SLAM #Robotics #Optimization #MachineLearning

---

## Chapter 5, Dense Map Representation (slot 5 of 18)

Image: `linkedin-images/final/chapter-05.png`

---

Halve your voxel size and your dense map costs eight times more. Resolution is not a detail. It's a cubic bill.

Chapter 5 of the SLAM Handbook Companion: dense maps. Voxel occupancy with log-odds fusion, TSDFs and marching cubes, surfels and meshes, and where neural fields and Gaussian splatting (an explicit, surfel-like representation) take the same problem.

The numbers keep you honest: a 10 × 10 × 3 metre volume at 4 bytes a voxel is 150 MB at 2 cm voxels, and 1.2 GB at 1 cm. Every voxel has to earn its place, because memory bandwidth is a budget too.

Shrink the demo's voxel size and watch the memory explode.

What's the finest resolution you've ever actually needed, and what did it cost you?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch5

#SLAM #Robotics #3DMapping #SpatialAI

---

## Chapter 6, Theoretical Properties (slot 6 of 18)

Image: `linkedin-images/final/chapter-06.png`

---

Which directions does your data actually determine? And where is your estimate just floating on a prior, looking confident?

Chapter 6 of the SLAM Handbook Companion asks the uncomfortable questions: gauge freedom, observability, what consistency really promises, and what it doesn't. (The consistency discussion is our companion extension beyond the chapter, flagged as such.)

The demo is one picture I wish I'd had years ago: weaken the anchor prior and the uncertainty ellipse stretches along the gauge direction, while the relative pose stays exactly as certain as before. Half of SLAM debugging is that ellipse.

Anyone who has chased a "drift" that was really an unobservable direction knows the feeling.

Do you check observability before tuning, or after the map misbehaves?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch6

#SLAM #Robotics #StateEstimation

---

## Chapter 7, Visual SLAM (slot 7 of 18)

Image: `linkedin-images/final/chapter-07.png`

---

A camera never measures distance. It measures direction. Visual SLAM is the machinery that turns enough directions, from enough viewpoints, into a metric map.

Chapter 7 of the SLAM Handbook Companion: feature-based vs direct methods, bundle adjustment, monocular scale ambiguity, and why stereo depth uncertainty grows with the square of distance.

The demo makes it visceral. Drag the point from 2 m to 10 m: a fixed half-pixel matching error grows from under 3 cm of depth error to about 0.69 m. The matching didn't get worse. The geometry did.

Every vision engineer has blamed the matcher for what was actually baseline arithmetic.

What's your honest usable range for stereo, and how did you learn it?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch7

#SLAM #Robotics #ComputerVision #VisualSLAM

---

## Chapter 8, LiDAR SLAM (slot 8 of 18)

Image: `linkedin-images/final/chapter-08.png`

---

LiDAR range stays precise with distance. Spatial resolution does not. Confusing those two is where a lot of LiDAR SLAM pain begins.

Chapter 8 of the SLAM Handbook Companion: deskewing, point-to-plane registration, submaps, degeneracy, the machinery for aligning points that get sparser and more anonymous the farther away they are.

With a fixed 0.2° beam step, neighbouring points on a wall are ~3.5 cm apart at 10 m, ~17.5 cm at 50 m, ~34.9 cm at 100 m. The sensor didn't get worse. The angular fan spread over more world.

Drag the demo wall from 10 m to 100 m and watch the sampling spread tenfold.

At what range do you stop trusting your registration, and is that number written down anywhere?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch8

#SLAM #Robotics #LiDAR #AutonomousVehicles

---

## Chapter 9, Radar SLAM (slot 9 of 18)

Image: `linkedin-images/final/chapter-09.png`

---

A radar detection is not a point. Treating it as one is a lie your estimator will eventually catch you in.

Chapter 9 of the SLAM Handbook Companion: radar SLAM. With 1 GHz of bandwidth, range resolution is ~15 cm at any distance. But a 2° beam means the cross-range footprint is ~0.35 m at 10 m and ~3.5 m at 100 m. Sharp in range, blurry in angle. The uncertainty is a wedge, not a dot.

Add Doppler ego-velocity from a single scan and multipath ghosts, and radar earns its place as the all-weather witness next to camera, LiDAR, and IMU.

Drag the demo's target range and watch the wedge grow while range resolution stays fixed.

Is radar in your stack yet, or still on the "someday" list?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch9

#SLAM #Robotics #Radar #SensorFusion

---

## Chapter 10, Event-based SLAM (slot 10 of 18)

Image: `linkedin-images/final/chapter-10.png`

---

What if the camera only reported change, and stayed silent about everything else?

Chapter 10 of the SLAM Handbook Companion: event-based SLAM. Each pixel fires only when its log brightness changes past a threshold, timestamped in microseconds. You give up the image and get time instead: no exposure blur, huge dynamic range, data only where the world is moving.

The estimator has to be rebuilt around that bargain, contrast maximization, continuous-time trajectories, and silence itself as a failure mode when nothing moves.

In the demo, slide the edge speed: a 10 ms exposure smears it 10 px at 1,000 px/s and 100 px at 10,000 px/s, while the event pixel-crossing time shrinks from 1 ms to 0.1 ms.

Where would microsecond timing actually change your system, or is it a solution looking for a problem?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch10

#SLAM #Robotics #EventCameras #ComputerVision

---

## Chapter 11, Inertial Odometry (slot 11 of 18)

Image: `linkedin-images/final/chapter-11.png`

---

An accelerometer bias of one milli-g, one thousandth of gravity, sounds like nothing.

Integrate it for ten seconds: half a metre of position error. Sixty seconds: about eighteen metres. And that's before gyro bias starts leaking gravity into your horizontal acceleration, where the error grows with the cube of time.

Chapter 11 of the SLAM Handbook Companion is inertial odometry: why the IMU is a superb short-term motion sensor and a terrible long-term position sensor, how preintegration squeezes hundreds of samples into one factor, and why visual-inertial fusion fixes scale but never yaw.

Drag the demo's bias and time sliders. That sawtooth, drift, correction, drift, is the heartbeat of almost every modern SLAM system.

What's the longest you'd trust your IMU alone?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch11

#SLAM #Robotics #SensorFusion #IMU

---

## Chapter 12, Leg Odometry (slot 12 of 18)

Image: `linkedin-images/final/chapter-12.png`

---

Leg odometry is an assumption with a sensor attached: the stance foot does not move.

Chapter 12 of the SLAM Handbook Companion is about why that assumption is so powerful, proprioception that works in darkness, dust, and featureless places where cameras and LiDAR give up, and why it drifts anyway.

Because slip is not noise that averages away. It's a slightly wrong ruler. At 5% slip over 100 strides of 0.60 m, odometry reports 60 m while the robot covered 57 m. No sensor malfunction. Just physics, quietly compounding.

Drag the demo's slip and step sliders and watch a 3 m error appear from nothing.

Which assumption in your stack is doing the most silent work?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch12

#SLAM #Robotics #LeggedRobots #Odometry

---

## Chapter 13, Boosting SLAM with Deep Learning (slot 13 of 18)

Image: `linkedin-images/final/chapter-13.png`

---

A learned depth map is a prior wearing the clothes of a measurement.

Chapter 13 of the SLAM Handbook Companion: boosting SLAM with deep learning. Learned features and matching, depth priors, semantics, and the design rule that keeps them honest. Weight every learned output by its demonstrated uncertainty, and keep a geometric referee on the field. Learning proposes; geometry disposes.

The demo shows why. With a −1 m prior bias under domain shift, 50% trust in the prior beats geometry alone (0.30 m vs 0.40 m error). At 90% trust, the estimate gets dragged to 0.86 m error. A helpful prior becomes the problem.

Anyone who has shipped a learned module knows the failure isn't average accuracy. It's confident wrongness off-distribution.

Where do you draw the line between learned prior and measurement?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch13

#SLAM #Robotics #DeepLearning #SpatialAI

---

## Chapter 14, Differentiable Volume Rendering (slot 14 of 18)

Image: `linkedin-images/final/chapter-14.png`

---

A map optimized to render well is evidence about geometry. It is not geometry itself.

Chapter 14 of the SLAM Handbook Companion: differentiable volume rendering. Density-and-colour fields, NeRFs, hash grids, 3D Gaussians, and the trap hiding in rendered depth. Expected depth is an average over where a ray might terminate, so an undecided field can report a surface floating in empty space.

The demo: a ray crosses a slab at 2–3 m, background at 6 m. At density 0.5/m the slab is only 39.3% opaque and rendered depth is 4.61 m, neither slab nor background. Raise the density and watch the phantom collapse onto the front face.

Would you let a robot plan against rendered depth? Under what conditions?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch14

#SLAM #Robotics #NeRF #3DReconstruction

---

## Chapter 15, Dynamic and Deformable SLAM (slot 15 of 18)

Image: `linkedin-images/final/chapter-15.png`

---

Stillness was never a property of the world. It was a modelling choice, and the world never signed it.

Chapter 15 of the SLAM Handbook Companion: dynamic and deformable SLAM. Motion segmentation, removing versus modelling moving objects, object-level tracking, deformation graphs, and the breakdown point hiding inside robust estimation.

The demo: points tracked for one second, a fraction on a person walking at 1.4 m/s. At 20% moving points, the naive average is biased by 0.28 m while the robust median is exactly zero. Push past half, and the median flips to the person's full displacement. The estimator believes the majority. The majority walked away.

Remove dynamics, or model them? Where's your line?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch15

#SLAM #Robotics #SpatialAI

---

## Chapter 16, Metric-Semantic SLAM (slot 16 of 18)

Image: `linkedin-images/final/chapter-16.png`

---

A geometric map knows something is in front of you. It doesn't know whether it's a chair you may push or a person you must not touch.

Chapter 16 of the SLAM Handbook Companion: metric-semantic SLAM. Lifting labels into a metric map, fusing them as probabilities, voxel-level versus object-level meaning, and the correlated-error trap that makes semantic maps certain and wrong.

The demo: a voxel equally likely chair or table, a classifier right 70% of the time. Three agreeing views give 92.7% chair. Ten give 99.98%. Then ask how independent thirty frames a second from the same viewpoint really are.

Anyone who has watched a classifier be wrong the same way 300 times knows that number is fiction.

How do you keep semantic confidence honest in your system?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch16

#SLAM #Robotics #SemanticMapping #SpatialAI

---

## Chapter 17, Towards Open-World Spatial AI (slot 17 of 18)

Image: `linkedin-images/final/chapter-17.png`

---

Show a closed-world robot something it was never trained on and it won't say "I don't know." It picks the closest label it has, often with high confidence.

In a map, that confident wrong label is worse than no label at all.

Chapter 17 of the SLAM Handbook Companion: open-world spatial AI and open-vocabulary queries by language. The episode adds its own extensions beyond the chapter, explicit unknown states, novelty as information, flagged as ours, not the book's.

The demo: search a map for mugs, 10 real ones among 90 other objects. Threshold 0.70 finds 6 mugs, zero false alarms. Threshold 0.50 finds 9, but 15 impostors come along and precision falls to 37.5%. There is no perfect threshold. Only a policy choice about which error you'd rather make.

Which error would you rather make?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch17

#SLAM #Robotics #SpatialAI #PhysicalAI

---

## Chapter 18, The Computational Structure of Spatial AI Systems (slot 18 of 18)

Image: `linkedin-images/final/chapter-18.png`

---

A SLAM system that is accurate but late is, for a moving robot, simply wrong. It describes the world of a second ago.

Real-time systems rarely fail by stopping. They fail by falling behind, silently, while every component reports success.

Chapter 18 of the SLAM Handbook Companion, the final chapter, is the computational structure of spatial AI: front end vs back end, keyframes as compression with judgment, explicit dropping policies, memory and energy budgets.

The demo: keyframes arrive twice a second. At 0.3 s of optimization each, utilization is 60% and the back end keeps up. At 0.8 s, only 75 of 120 keyframes get processed in a minute; 45 sit in backlog that would take ~36 s to drain. Utilization near 100% is not efficiency. It's fragility.

That completes all 18 chapters. Thank you to everyone who listened, played, and argued in the comments.

What's the first thing you'd drop when your pipeline falls behind?

Episode + demo: https://islamaali.github.io/the_slam_handbook_companion/#ch18

#SLAM #Robotics #SpatialAI #PhysicalAI

---
