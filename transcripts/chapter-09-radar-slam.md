# Chapter 9 — Radar SLAM: Sharp in Range, Blurry in Angle

*SLAM Handbook Companion · 8 min 16 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch9) · [All transcripts](README.md)*

> **Editor's note:** Direct / correlation-based radar methods can outperform point-feature methods, especially in feature-poor settings, but "usually beat" overstates it — there is no universal ranking. Direct methods also lean on a stationary-returns assumption that dynamic objects and radar noise artifacts can violate.

---

**Za3bola:** Welcome to the SLAM Handbook Companion. I am Za3bola, and this is Chapter nine, on radar SLAM. It is an unofficial companion, with original explanations of ideas from the SLAM Handbook, and Alex and I are AI hosts.

**Alex:** Radar is the sensor people reach for when the weather turns. Cameras lose contrast in fog, and LiDAR returns get scattered by rain and dust, but millimeter-wave radar keeps seeing structure. The catch is that what it sees is strange: very precise in one direction, blurry in another, and haunted by reflections that never touched a real surface.

**Za3bola:** Start with how an automotive radar measures anything at all. Most use frequency-modulated continuous wave, usually shortened to F M C W. The sensor transmits a chirp, a tone whose frequency ramps up over a short interval, and listens for the echo. Because the echo left earlier, its frequency lags the tone being transmitted right now. That lag, the beat frequency, grows with the round-trip delay, so it tells you the range.

**Alex:** And range resolution is set by bandwidth, not by how clever the processing is. Resolution is roughly the speed of light divided by twice the bandwidth. With one gigahertz of bandwidth, two reflectors about fifteen centimeters apart in range can still be separated. Push to four gigahertz and you are near four centimeters. That is genuinely precise.

**Za3bola:** Now the asymmetry. Direction is estimated from phase differences across an antenna array, and a compact array at these wavelengths gives an angular beamwidth of a degree or a few degrees. That sounds small until you multiply by distance. Our interactive demo for this chapter uses a two-degree beam. At ten meters, the cross-range footprint is about thirty-five centimeters. At fifty meters, it is about one point seven five meters. At one hundred meters, about three point five meters.

**Alex:** So a radar detection is a thin slice in range and a wide wedge in angle, like a slice of pie stretched outward. Slide the range in the demo and watch that wedge grow while the fifteen-centimeter range resolution stays fixed. That single picture explains most of radar SLAM: the measurement noise is strongly anisotropic, and any estimator that treats a detection as a round dot with equal uncertainty in every direction is lying to itself.

**Za3bola:** Radar gives one more gift that neither a camera nor a typical LiDAR gives directly: radial velocity, from the Doppler shift. Repeat the chirps and watch the phase of the echo rotate from chirp to chirp. That rotation rate is proportional to how fast the target approaches or recedes along the line of sight.

**Alex:** For a moving platform, that is gold. Every static object in the scene appears to move toward or away from you depending on its bearing and your velocity. Fit that pattern across many detections and you can estimate your own ego-velocity from a single scan, with no scan matching and no landmarks. It is like feeling the wind of your own motion, measured object by object.

**Za3bola:** With caveats. Doppler only sees the radial component, so motion sideways to the beam is invisible in that measurement. Velocity also wraps around: beyond an unambiguous limit set by the chirp repetition rate, a fast target aliases to a slower, wrong velocity. And moving objects contaminate the fit, so robust estimation, the Chapter three toolbox, has to reject the detections that do not agree with one rigid ego-motion.

**Alex:** The raw output also looks different from a LiDAR point cloud. A spinning scanning radar, the kind used in a lot of radar SLAM research, sweeps a narrow beam around and produces a polar image: range along one axis, azimuth along the other, brightness for returned power. Automotive arrays instead produce sparse detections or a range-azimuth heatmap, and newer imaging radars add a coarse elevation dimension, which is why people call them four D: range, azimuth, elevation, and Doppler.

**Za3bola:** Turning that into SLAM means choosing what to match. One route is feature based: extract peaks, corners, or stable reflectors, then associate them across scans. The problem is that radar reflectors are not stable little landmarks. Whether a surface returns energy depends on its angle, material, and roughness at millimeter scales. A metal sign can blaze at one viewpoint and vanish a few degrees later, because a smooth surface reflects like a mirror, sending the energy away from the sensor.

**Alex:** The other route is direct or correlation based: align whole scans, or local submaps, by maximizing agreement of the returned-power images, often with Fourier-based methods that are fast and tolerant of the blur. That fits the physics. Radar does not give you crisp points, so methods that use the whole smeared pattern, with its anisotropic uncertainty built in, usually beat methods that pretend each detection is a surveyed nail.

**Za3bola:** Then there is multipath, radar's signature ghost. The signal can bounce off a guardrail, then a truck, then back to the sensor, arriving late and from the wrong direction. The estimator sees a convincing object behind a wall or mirrored across a metal surface. Multipath is not random noise; it is structured, repeatable, and geometrically consistent with a false world, which makes it far more dangerous than speckle, the grainy interference pattern that makes radar images shimmer.

**Alex:** Speckle deserves a sentence of its own. Many small scatterers inside one resolution cell interfere, so the measured power fluctuates even when nothing moves. Thresholding that into detections means weak real objects flicker in and out. Good radar front ends carry some of that uncertainty forward instead of committing to a hard list of points too early.

**Za3bola:** Place recognition follows the same logic. A radar scan from the same place in different weather looks far more similar to itself than a camera image does, which makes radar attractive for loop closure in rain, fog, snow, and darkness. Descriptors built on the polar image, or learned embeddings of it, can propose candidate revisits. But the angular blur means many places look alike, so geometric verification still has to confirm the match before it becomes a loop-closure factor.

**Alex:** Calibration and timing matter just as they did for LiDAR, with a twist. The antenna array's phase calibration decides whether azimuth estimates are biased, and a small angular bias becomes a large lateral error at range, exactly the wedge from our demo. Mounting the radar behind a bumper adds refraction and attenuation that vary with water and dirt on the surface.

**Za3bola:** So where does radar sit in a full system? Rarely alone, and that is fine. It is the all-weather witness: Doppler velocity that constrains ego-motion when vision degrades, long-range detections through fog, and a place-recognition signal that survives night and storms. Fused with an inertial unit, which we reach in Chapter eleven, and with camera or LiDAR geometry, each sensor covers the others' failure modes.

**Alex:** The honest summary is that radar trades angular sharpness for robustness and velocity. Respect the wedge-shaped uncertainty, expect ghosts from multipath, use Doppler as a first-class measurement, and it earns its place. Pretend it is a cheap LiDAR, and it will confidently map objects that were never there.

**Za3bola:** That is Chapter nine. Try the demo slider: pick a range, and compare the fixed fifteen-centimeter range resolution with the growing cross-range footprint. Next time, Chapter ten, where the camera stops taking pictures and starts reporting changes, in event-based SLAM.
