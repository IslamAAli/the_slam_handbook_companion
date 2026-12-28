# Chapter 8 — LiDAR SLAM: Precise Range, Sparse World

*SLAM Handbook Companion · 10 min 46 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch8) · [All transcripts](README.md)*

---

**Za3bola:** Welcome to the SLAM Handbook Companion. I am Za3bola, and with Alex, we are working through the SLAM Handbook one chapter at a time, in our own words. This is an unofficial companion, and today we reach Chapter Eight, LiDAR SLAM.

**Alex:** Last chapter, the camera measured directions and had to fight for depth. A laser scanner sounds like the opposite bargain. It measures depth directly, so is the problem simply solved?

**Za3bola:** It is a different problem, not a solved one. A LiDAR sends out pulses of light and times their return, or measures the phase of a modulated beam, so each return gives a range along a known direction. Multiply range by direction and you get a point in three dimensional space. Do that hundreds of thousands of times a second and you have a point cloud. The range can be accurate to a few centimetres at tens of metres, in darkness, with no texture required. That is why LiDAR SLAM became the workhorse for self driving cars, warehouse robots, and mapping vehicles.

**Alex:** But each point is just a point. No colour, no label, no identity.

**Za3bola:** Exactly, and that is the catch. A camera pixel at least carries appearance, so you can describe a corner and recognize it later. A LiDAR point carries geometry and sometimes return intensity, and nothing else. Two scans of the same street are two clouds of anonymous points, sampled at slightly different places. LiDAR SLAM is mostly the art of aligning those clouds, deciding which points correspond, and doing it fast enough and robustly enough that the alignment never quietly slides into a wrong answer.

**Alex:** There is another catch I remember. A spinning scanner does not take a snapshot.

**Za3bola:** Right. A classic spinning LiDAR sweeps its beams around over, say, a tenth of a second. If the vehicle moves during that sweep, the first points and the last points were captured from different poses. Treating the scan as one rigid snapshot bends walls and smears corners. This is motion distortion, and correcting it is called deskewing. You estimate the motion during the sweep, often from an inertial sensor or from the previous scan alignment, and you transform each point to a common reference time. Newer solid state scanners have different scanning patterns, but the principle survives. Every point has its own timestamp, and honest systems use it.

**Alex:** So how does alignment itself work? The classic name is I C P, iterative closest point.

**Za3bola:** I C P alternates two steps. Given a guess of the relative pose between two clouds, pair each point in one cloud with its nearest neighbour in the other. Then solve for the rigid transform that best brings the pairs together. Repeat until it settles. It is simple, general, and entirely dependent on the initial guess being close enough that the nearest neighbours are mostly the right partners. Point to point I C P pulls matched points exactly together. Point to plane I C P instead measures the error along the surface normal of the target point, which lets points slide along a wall without penalty. That small change matters enormously, because LiDAR samples surfaces, not identifiable landmarks. Two scans of a flat wall almost never hit the same physical spots, and point to plane knows that is fine.

**Alex:** And the alternatives, like N D T, the normal distributions transform?

**Za3bola:** N D T divides space into cells and summarizes the points in each cell as a Gaussian, a mean and a covariance. Aligning a scan then means finding the pose that makes its points most probable under those Gaussians. It smooths the objective, which can widen the basin of convergence, at the cost of cell size choices and some precision. Feature based systems take yet another route. The famous LOAM family extracts edge points, where the surface bends sharply, and planar points, where it is flat, then matches edges to lines and planes to planes. Fewer, better chosen constraints, computed very fast. Modern systems blend all of this, often registering each new scan against a local map or submap rather than only the previous scan, which reduces drift and averages out sampling noise.

**Alex:** That raises the architecture question. Odometry first, mapping second?

**Za3bola:** Usually, yes. A fast front end estimates motion scan by scan, or scan to local map, at the sensor rate. A slower back end builds submaps, inserts loop closure constraints when the vehicle revisits a place, and optimizes the pose graph, which is the factor graph machinery from Chapter One wearing different clothes. Submaps are the unit of honesty. Each submap is built from nearby scans and treated as rigid, so when loop closure says the trajectory bent, whole submaps move rather than millions of individual points being re optimized.

**Alex:** Now the demo on the companion website, because LiDAR has a sparsity problem people underestimate.

**Za3bola:** The demo fixes the angular step between neighbouring beams at two tenths of a degree, a plausible horizontal resolution, and lets you drag the distance to a wall. At ten metres, neighbouring points on that wall sit about three and a half centimetres apart, a dense, satisfying sampling. At fifty metres, the spacing is about seventeen and a half centimetres. At one hundred metres, about thirty five centimetres. Nothing about the sensor changed. The same angular fan simply spreads over more world. And vertically it is usually worse, because a scanner might have sixty four beams spread over thirty degrees, which is nearly half a degree between rows. Far away, a pedestrian might be a handful of points, and a thin pole might fall between beams entirely. Range precision stays excellent while spatial resolution quietly evaporates. That is the LiDAR bargain in one slider.

**Alex:** Which connects to degeneracy, the corridor problem from Chapter Three.

**Za3bola:** Directly. Registration is only as strong as the geometry it can see. In a long tunnel or a warehouse aisle with smooth parallel walls, sliding along the corridor changes the alignment cost very little, so that direction is weakly constrained. The Hessian of the registration cost tells you this, through its small eigenvalues, and good systems detect degeneracy and lean on other sensors or priors in exactly those directions instead of trusting a meaningless optimum. A highway with guardrails, an open field, a parking garage with repeating pillars, each has its own degenerate or ambiguous directions.

**Alex:** Loop closure must also be harder without appearance.

**Za3bola:** It is pure geometry recognition. One influential idea, Scan Context, encodes a scan as a polar grid of maximum heights, turning place recognition into image like matching that is robust to revisiting from the opposite direction. Learned descriptors now do similar jobs. But a geometric match still needs verification, because two different intersections can have very similar shapes. And the dynamic world keeps interfering. Cars and pedestrians move between scans, so their points disagree with the static map. Robust kernels, moving object filters, and intensity or semantic cues all help, but a busy street is fundamentally a scene where a large fraction of your measurements belong to things that will not be there in ten seconds.

**Alex:** And the environment fights back in other ways. Rain, fog, snow, dust.

**Za3bola:** Each return that bounces off a raindrop or a dust cloud is a point floating where no surface is. Exhaust plumes, spray from tyres, and vegetation all produce soft, unstable geometry. One more failure mode from practice, beyond what the chapter itself covers, is glass. It is worse in the opposite way. It can reflect the beam away or let it through, so a glass facade may be invisible or may show the room behind it. Calibration underlies everything. If the extrinsic transform between the LiDAR and the vehicle, or between multiple LiDARs, is off by a degree, the map ghosts and bends, walls smear, and registration residuals grow in ways that look like sensor noise. Time synchronization errors do the same damage through the deskewing step.

**Alex:** So why does LiDAR still dominate where accuracy matters most?

**Za3bola:** Because metric geometry, measured directly, at long range, in the dark, is an extraordinary foundation. There is no scale ambiguity, no initialization dance, no dependence on lighting or texture. The weaknesses are sparsity at distance, anonymity of points, cost, and degenerate geometry. The modern direction is fusion and learning on top of the geometric core. Inertial sensors deskew and bridge dropouts, which is Chapter Eleven. Cameras add semantics and dense appearance. Learned features and place descriptors, arriving in Chapter Thirteen, attack correspondence and recognition. But registration, the disciplined alignment of anonymous points against surfaces, remains the heart of the system.

**Alex:** The one sentence version?

**Za3bola:** LiDAR SLAM trades the camera's rich appearance for precise, anonymous range, and everything in the chapter, deskewing, point to plane registration, submaps, degeneracy detection, and geometric loop closure, exists to align those points honestly before sparsity and ambiguity can mislead you. Next time, Chapter Nine moves to radar, a sensor that measures range and velocity through weather that blinds both cameras and lasers. Before then, try the demo on the website. Drag the wall from ten metres to one hundred and watch the point spacing grow tenfold. The sensor did not get worse. The geometry spread out, and designing around that fact is most of LiDAR SLAM.
