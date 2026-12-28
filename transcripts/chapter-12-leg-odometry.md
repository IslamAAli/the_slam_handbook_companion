# Chapter 12 — Leg Odometry: Trusting the Foot That Stands Still

*SLAM Handbook Companion · 10 min 24 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch12) · [All transcripts](README.md)*

> **Editor's note (general context):** The observability discussion — roll and pitch anchored by gravity, absolute position and yaw unobservable — is standard general context beyond the chapter, included to frame the drift behaviour.

---

**Za3bola:** Welcome back to the SLAM Handbook Companion. I am Za3bola, and today we reach Chapter Twelve, leg odometry for SLAM.

**Alex:** And I am Alex. Last time, the inertial sensor was the fast witness with a wandering memory. Today the witness has feet, knees, and joint encoders, and it makes one beautifully simple promise.

**Za3bola:** The promise is this. If a foot is planted firmly on the ground, that foot is not moving through the world. So if we know where the foot is relative to the robot body, and how that relative position is changing, we can turn the problem around and infer how the body itself is moving.

**Alex:** That is the whole trick, and also the whole danger. Leg odometry is excellent exactly when the planted foot really is planted, and it quietly lies when the foot slips, sinks, rolls, or was never in contact in the first place.

**Za3bola:** Start with the sensors. A legged robot usually knows its joint angles from encoders. It may also measure joint torques, motor currents, foot forces, or simple contact switches. Add an inertial measurement unit on the body, and you have proprioception, meaning the robot sensing its own configuration and motion rather than looking at the outside world.

**Alex:** From the joint angles, forward kinematics gives the position of each foot relative to the body. Differentiate that relationship and you get the Jacobian, which maps joint velocities to foot velocity relative to the body.

**Za3bola:** Now impose the contact constraint. A stance foot has zero velocity in the world. The world velocity of the foot equals the body velocity, plus the effect of body rotation, plus the foot velocity relative to the body. Set that sum to zero, rearrange, and the body velocity falls out.

**Alex:** In plain language, if the planted foot is sweeping backward relative to the body at one metre per second, then the body must be travelling forward at one metre per second over that foot. It is the same intuition as a person walking. Your stance foot stays behind you on the pavement while your body passes over it.

**Za3bola:** With several feet on the ground, each contact gives its own estimate of body motion. A quadruped in a trot may have two feet down, and in a crawl it may have three. Those estimates rarely agree perfectly, so the estimator combines them, usually weighting each foot by how trustworthy its contact appears to be.

**Alex:** That weighting matters. A foot carrying a large normal force on firm ground deserves more trust than a toe that has just brushed a rock. Contact probability, measured force, and the consistency of the residuals can all shape the covariance, which is the estimator's way of saying how much to believe each measurement.

**Za3bola:** Which brings us to the first hard subproblem, knowing when contact actually happens. A force sensor can cross a threshold. Joint torque residuals can reveal that the leg has hit something the model did not predict. Kinematics can help too, because a foot near the expected ground height and moving slowly downward is probably in stance.

**Alex:** Every method has failure modes. Thresholds chatter when a foot bounces. Force sensors drift and saturate. Torque based detection can confuse a leg collision with ground contact. And timing errors are surprisingly expensive. At a body speed of one metre per second, a contact declared fifty milliseconds late misplaces that event by five centimetres.

**Za3bola:** Five centimetres once is not a disaster. Five centimetres with the same sign at every step is a systematic scale or bias error, and systematic errors are the ones that accumulate into metres.

**Alex:** Slip is the clearest example, and it is what today's interactive demo lets you play with. The demo defines a nominal stride of sixty centimetres and a slip fraction, meaning the share of each stride that is lost because the foot slides instead of holding.

**Za3bola:** Try five percent slip over one hundred steps. The odometry happily reports sixty metres travelled. The robot actually covered fifty-seven metres. Three metres of error appeared without a single sensor malfunctioning, because the assumption underneath the measurement was violated.

**Alex:** Push the slip to ten percent and the same walk produces six metres of error. That is why leg odometry error is often described as growing in proportion to distance travelled. It behaves less like random noise that averages away, and more like a slightly wrong ruler.

**Za3bola:** Calibration errors create the same kind of wrong ruler. If a leg segment is modelled a little too long, if an encoder has an offset, if there is backlash in a gearbox, or if the foot is a rounded ball that rolls rather than a point that pivots, the kinematics will convert joint motion into body motion with a consistent distortion.

**Alex:** Terrain adds its own opinions. Sand and mud deform under load, so the foot moves downward and backward even while it is genuinely in contact. Grass compresses. Loose gravel shifts. On ice, the foot may hold for part of stance and then break free, which is worse than steady slip because the estimator receives a sudden, confident, wrong measurement.

**Za3bola:** Good leg odometry therefore does not just compute a velocity and hope. It checks residuals. If three feet agree on the body motion and the fourth disagrees wildly, that fourth foot is probably slipping or caught on something, and its weight should collapse. Robust estimation, the subject of Chapter Three, returns here wearing hiking boots.

**Alex:** The estimator around all this is often a filter or a factor graph. The state typically includes body position, velocity, and orientation, plus inertial biases. Contact feet can even become states themselves, with each planted foot treated as a temporary landmark whose world position should stay fixed until liftoff.

**Za3bola:** That contact point formulation is elegant. When a foot touches down, the estimator creates a landmark at that spot. While contact lasts, measurements tie the body to that fixed point. When the foot lifts, the landmark is retired. It is SLAM in miniature, except the landmarks are footprints and they are only trusted for a fraction of a second.

**Alex:** There is also a family of invariant extended Kalman filters designed for exactly this structure. The idea is to formulate the error dynamics so that the geometry of rotation and contact is respected, which improves consistency, meaning the estimator's stated uncertainty better matches its real error.

**Za3bola:** But no formulation escapes the observability limits. Legs and an inertial sensor can estimate roll and pitch well, because gravity gives an absolute reference for tilt. They cannot observe absolute position, and they cannot observe absolute yaw, the heading around the gravity axis. Heading drifts slowly, and position drifts with distance.

**Alex:** So why use leg odometry at all, if cameras and LiDAR can see the world? Because proprioception works when exteroception struggles. It does not care about darkness, dust, smoke, featureless walls, or a camera covered in mud. It runs at high rate, it is smooth between exteroceptive corrections, and it knows about contact events that a camera might never see.

**Za3bola:** In a full SLAM system, leg odometry is usually the backbone and the exteroceptive sensor is the corrector. LiDAR or visual SLAM fixes the accumulated drift and provides loop closures, while the legs and inertial sensor carry the estimate through fast motion and brief sensor dropouts. Each covers the other's weakness.

**Alex:** The contact information is useful beyond odometry, too. A foot that lands higher or lower than expected is telling you about terrain height. A foot that slips repeatedly is telling you about friction. Force patterns can hint at whether the ground is rigid, soft, or unstable, which feeds back into footstep planning and traversability mapping.

**Za3bola:** There are regimes where the whole approach breaks down. During a jump or a running flight phase, no foot is in contact, so there is no constraint to exploit and the inertial sensor is on its own. During a fall or a stumble, contacts arrive in unexpected places with large impacts, and a wise estimator inflates its uncertainty rather than trusting tidy assumptions.

**Alex:** Humanoid robots add another twist. With only two feet, and often only one in stance, there is far less redundancy for detecting a bad contact. Balance control and state estimation become tightly coupled, because the same contact model that tells you where you are also decides whether you are about to fall over.

**Za3bola:** Let us pull the threads together. Leg odometry turns joint encoders, contact detection, and an inertial sensor into body motion, by assuming stance feet are stationary. Its strengths are rate, smoothness, and independence from the visual environment. Its weaknesses are slip, terrain deformation, calibration error, and contact mistakes, all of which produce drift that grows with distance.

**Alex:** And the design lesson generalises beyond legs. Every odometry source is an assumption with a sensor attached. Wheel odometry assumes rolling without slipping. Visual odometry assumes a mostly static scene. Leg odometry assumes the foot that stands still really is standing still.

**Za3bola:** So when you try the demo, do not just admire the three metre error at five percent slip. Ask what your estimator would need to notice that error on its own. Residual checks between feet, force signatures, and an exteroceptive corrector are the answers the field has built.

**Alex:** Next time, Chapter Thirteen, we ask what deep learning can add to SLAM, and what it quietly takes away. Until then, mind your footing.

**Za3bola:** And trust, but verify, every planted foot. Thanks for listening.
