# Chapter 11 — Inertial Odometry: The Fast Witness with a Wandering Memory

*SLAM Handbook Companion · 9 min 27 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch11) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to the SLAM Handbook Companion. I am Za3bola, and this is Alex. Today is Chapter Eleven, inertial odometry, the chapter about the sensor that never looks at the world at all.

**Alex:** Which sounds like a strange thing to build localization on. A camera sees landmarks, a LiDAR measures ranges, radar measures velocity. An inertial measurement unit, an I M U, just sits inside the robot feeling its own motion. Why is that so valuable?

**Za3bola:** Because it feels that motion hundreds or thousands of times per second, in the dark, in fog, facing a blank wall. It is the fastest witness you have. The catch, and really the whole chapter, is that it is a witness with a slowly wandering memory. Integrate its readings and you get beautiful short-term motion. Integrate them for a minute and you can be tens of metres from where you think you are.

**Alex:** Let us start with what it actually measures. Two parts, right? Gyroscopes and accelerometers.

**Za3bola:** Exactly. The gyroscope measures angular velocity, how fast the body is rotating about each axis. Integrate that and you track orientation. The accelerometer is subtler. It does not measure acceleration in the everyday sense. It measures specific force, which is acceleration minus gravity, expressed in the sensor's own rotating frame.

**Alex:** That is the famous elevator puzzle. Sitting still on a table, the accelerometer reports about nine point eight metres per second squared pointing up.

**Za3bola:** Because the table is pushing up on it. In free fall it would report zero, even though it is accelerating downward at nine point eight. So to recover real acceleration you need to know which way is down, rotate the measurement into a fixed frame, and add gravity back in. Then integrate once for velocity, and again for position.

**Alex:** And that double integration is where the trouble lives.

**Za3bola:** It is. Every error gets integrated, and position errors grow with the square of time, or worse. Suppose the accelerometer has a tiny constant bias, an offset of one milli-g, one thousandth of gravity. That sounds negligible. After ten seconds of pure integration, the position error is about half a metre. After sixty seconds, it is about eighteen metres.

**Alex:** Eighteen metres from one thousandth of gravity. And that is before the gyroscope misbehaves.

**Za3bola:** The gyroscope is worse in a sneaky way. A small gyro bias slowly tilts your estimate of which way is down. Once your gravity direction is off by a small angle, a slice of gravity leaks into your horizontal acceleration. Now the false acceleration itself grows with time, so position error grows with the cube of time. That cubic term is why unaided inertial navigation with cheap sensors falls apart so fast.

**Alex:** We built the companion demo around exactly that first calculation. There are two sliders, one for accelerometer bias in milli-g and one for how long you integrate. Drag the time slider and watch the error curve bend upward. One milli-g for ten seconds, half a metre. Five milli-g for thirty seconds, about twenty-two metres. It makes the point faster than any equation.

**Za3bola:** And it also explains the design pattern of the whole field. Nobody sensible uses an I M U alone for long. You use it as the high-rate backbone, and you let another sensor, a camera, a LiDAR, a G P S receiver, periodically arrest the drift. Between corrections, the I M U carries you through fast motion, blur, and brief dropouts. That marriage is inertial odometry.

**Alex:** So what does the estimator actually keep track of?

**Za3bola:** Typically position, velocity, orientation, and, crucially, the biases of both the gyroscope and the accelerometer. The biases are not constants you calibrate once in the factory. They wander slowly with temperature and time, so the estimator treats them as states to be estimated online, usually modelled as a random walk. The other sensors provide the evidence that pins them down.

**Alex:** That connects back to Chapter One, the factor graph. How do hundreds of I M U readings per second fit into a graph whose other nodes might be camera keyframes at ten hertz?

**Za3bola:** Through preintegration, which is the chapter's central trick. Between two keyframes, you summarize all the I M U samples into a single relative-motion constraint: how much the orientation, velocity, and position should have changed, given the biases. You compute that summary once, in a local frame, so that when the optimizer later adjusts the bias estimates, you can correct the constraint with a cheap linear approximation instead of re-integrating hundreds of samples.

**Alex:** So the graph stays small, but no measurement is thrown away.

**Za3bola:** Precisely. Preintegration is what makes tightly coupled visual-inertial odometry practical in an optimizer. The alternative family is filtering, most famously the multi-state constraint Kalman filter, which keeps a sliding window of past camera poses in the state and updates them with feature observations. Filters are fast and causal. Optimizers relinearize and usually squeeze out more accuracy. Both are estimating the same physics.

**Alex:** Loosely coupled versus tightly coupled is another distinction people throw around.

**Za3bola:** Loosely coupled means each sensor first produces its own pose estimate, and you fuse the poses. Simple, modular, but you throw away information and inherit each module's failures. Tightly coupled means raw measurements, camera bearings, LiDAR points, I M U samples, all constrain one shared state. It is more work and far more robust when one sensor is struggling, which is exactly when you need help.

**Alex:** What does the I M U give a camera system specifically? We talked in Chapter Seven about monocular scale ambiguity.

**Za3bola:** It resolves it. A camera alone cannot tell a small nearby room from a large distant one. But the accelerometer feels real acceleration in metres per second squared, and gravity gives an absolute reference for roll and pitch. Fuse them and the trajectory gains metric scale and a known up direction. What remains unobservable is global position and heading, yaw, because rotating the whole trajectory about the gravity axis changes nothing the sensors can feel. That is Chapter Six gauge freedom, wearing inertial clothes.

**Alex:** Initialization sounds delicate. At startup you do not know velocity, gravity direction in your frame, biases, or scale.

**Za3bola:** It is one of the genuinely hard parts. Visual-inertial initialization typically runs a short structure-from-motion reconstruction, aligns it with the preintegrated I M U motion, and solves for gravity, velocity, scale, and gyro bias together. Get it wrong and the system may converge to a tilted, wrongly scaled world, or never converge at all. Many real-world failures blamed on the estimator are really initialization failures.

**Alex:** And calibration. The I M U and camera are not in the same place or perfectly aligned.

**Za3bola:** Right, you need the rigid transform between them, and the time offset between their clocks. A few milliseconds of time offset during fast rotation looks exactly like a spatial misalignment, and the estimator will happily bend the trajectory to explain it. Good systems either calibrate these carefully offline or estimate them online. The same goes for LiDAR-inertial systems, where the I M U also de-skews each scan, undoing the motion during the sweep that we discussed in Chapter Eight.

**Alex:** What breaks in practice? Vibration must be brutal for a sensor that measures acceleration.

**Za3bola:** Vibration, saturation when a shock exceeds the measurement range, temperature-driven bias shifts, and aggressive motion that excites every modelling error at once. There is also a characterization tool worth knowing, the Allan variance, which separates white noise from bias instability by watching how the averaged reading behaves over different time scales. It tells you, honestly, how long your particular I M U can be trusted between corrections.

**Alex:** So the one-sentence summary?

**Za3bola:** The I M U is a superb short-term motion sensor and a terrible long-term position sensor, and inertial odometry is the art of letting other sensors correct it before the double integral runs away. Try the demo sliders, then imagine a camera keyframe arriving every tenth of a second to reset that curve. That sawtooth, drift and correction, drift and correction, is the heartbeat of almost every modern S L A M system.

**Alex:** Next chapter, we trade inertial sensing for something even more embodied, leg odometry, where the robot's own footsteps become the measurement. See you there.
