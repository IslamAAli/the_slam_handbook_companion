# Chapter 7 — Visual SLAM: Geometry from Bearings Alone

*SLAM Handbook Companion · 10 min 37 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch7) · [All transcripts](README.md)*

> **Editor's note:** Depth cameras do not all sidestep triangulation entirely — structured-light and active-stereo sensors triangulate, while time-of-flight sensors measure range directly. The episode's shorthand should be read with that distinction.

---

**Za3bola:** Welcome to the SLAM Handbook Companion. I am Za3bola, and with Alex, we are working through the SLAM Handbook one chapter at a time, in our own words. This is an unofficial companion, and today we reach Chapter Seven, Visual SLAM.

**Alex:** Visual SLAM is where the abstractions of the first six chapters meet a real sensor, and the sensor is a strange one. A camera does not measure distance. It does not measure position. What does it actually measure?

**Za3bola:** A direction. Each pixel tells you that some piece of the world lies somewhere along a ray leaving the camera, but not how far along that ray. A point one metre away and a point one hundred metres away can land on exactly the same pixel. That single fact, that a camera is a bearing sensor, shapes everything in this chapter.

**Alex:** So how do you ever get depth back?

**Za3bola:** From motion and from multiple viewpoints. Move the camera sideways, and nearby points shift across the image more than distant ones. That shift is parallax, and parallax is depth information. Triangulation is just the disciplined version of that observation. Two rays from two known camera positions, pointing at the same physical point, intersect at the point. But notice the chain of dependencies. To triangulate, you need the camera poses. To get the poses, you need points. Visual SLAM is the art of bootstrapping both at once, which is exactly the chicken and egg structure that makes it SLAM rather than mere tracking.

**Alex:** And the geometry that ties it together is reprojection error.

**Za3bola:** Yes. Take a three dimensional point, project it through the camera model into an image, and compare where it lands with where you actually observed it. That two dimensional difference, in pixels, is the residual. Bundle adjustment is the optimization that adjusts all the camera poses and all the points together to make those residuals small. It is the factor graph idea from Chapter One, specialized to cameras, and it is why visual SLAM can be so accurate. Every observation constrains the whole structure, and the errors are measured in the units the sensor actually reports, which are pixels.

**Alex:** There are two classic philosophies for getting those observations in the first place. Feature based and direct.

**Za3bola:** Feature based methods detect distinctive corners or blobs, describe the patch around each one, and match descriptions across images. Systems in the family of ORB SLAM are the famous example. The strengths are robustness to lighting change, wide baselines, and a natural vocabulary for recognizing places you have visited before. The weakness is that you throw away most of the image. A white wall has no corners, so a feature method sees nothing there, even though a human sees a wall.

**Alex:** And direct methods use the pixels themselves.

**Za3bola:** Direct methods assume that a point keeps roughly the same brightness as the camera moves, and they solve for the motion and depth that best explain how the image warped. They can use edges and gentle gradients that feature detectors ignore, and they produce semi dense maps as a by product. But the brightness constancy assumption is fragile. Change the exposure, turn on a light, or move too fast, and the model breaks. They also tend to need small motion between frames, because the optimization is only well behaved near the answer. Semi direct methods sit in between, tracking small patches directly while still building a sparse map of points.

**Alex:** Whichever front end you choose, you cannot run bundle adjustment on every frame forever. That is where keyframes come in.

**Za3bola:** Keyframes are the frames worth remembering, chosen when the camera has moved enough to add new information or see new territory. Between keyframes, a lightweight tracking step estimates the current pose against the existing map. Behind the scenes, a covisibility graph records which keyframes see the same points, so local bundle adjustment only optimizes the neighbourhood that matters. That division of labour, fast tracking in the foreground and careful optimization in the background, is the architecture that made real time visual SLAM practical on ordinary hardware.

**Alex:** Now the uncomfortable question from Chapter Six. What can a single camera not know?

**Za3bola:** Scale. If you double the size of the whole world and double every camera translation, every image looks identical. A monocular system recovers the scene only up to a similarity transform, seven degrees of freedom of gauge freedom instead of six. There is no way around it with images alone. You fix scale by adding information, a known object size, an inertial sensor, a wheel encoder, or a second camera.

**Alex:** Which brings us to stereo, and to today's interactive demo on the companion website.

**Za3bola:** A stereo pair is two cameras separated by a known baseline. The same point appears shifted between the two images, and that shift, the disparity, gives depth directly. In the demo, the focal length is six hundred pixels, the baseline is twelve centimetres, and you drag the distance to a point. At two metres, the disparity is thirty six pixels, and half a pixel of matching error costs you under three centimetres of depth. At ten metres, the disparity has shrunk to about seven pixels, and the same half pixel error costs roughly sixty nine centimetres. Depth uncertainty grows with the square of distance. That is not a software limitation. It is geometry, and it is why stereo is superb nearby and quietly unreliable far away.

**Alex:** And depth cameras, the red green blue plus depth sensors, sidestep triangulation entirely.

**Za3bola:** They measure range per pixel, usually with structured light or time of flight, so initialization is trivial and scale is absolute. The price is range, power, and performance in sunlight. Each camera configuration is really a different bargain about where your depth information comes from and how it fails.

**Alex:** Initialization deserves a moment, because monocular systems have to start somewhere.

**Za3bola:** With no map and no scale, the system watches the first frames and tries to explain the image motion with a relative pose and a set of points. Two classic models compete, a homography, which fits a flat scene or a purely rotating camera, and the essential matrix, which fits general three dimensional structure. Choosing wrong, or initializing during pure rotation when there is no parallax at all, gives you a map that is confident and wrong. Many visual SLAM failures are actually initialization failures that only become visible a minute later.

**Alex:** Then there is the long term problem, recognizing that you have been somewhere before.

**Za3bola:** Place recognition usually converts each keyframe into a bag of visual words and searches for similar keyframes from the past. A candidate match still has to pass geometric verification, because similar looking places are not necessarily the same place, which was the perceptual aliasing warning from Chapter Three. When a loop closure is verified, the correction is spread through the pose graph, and for monocular systems it also has to fix scale drift, so the correction lives in similarity transforms rather than rigid ones. Relocalization is the same machinery pointed at recovery. When tracking is lost, the system recognizes a known place and re anchors itself in the map.

**Alex:** Let us collect the failure modes, because visual SLAM has a distinctive list.

**Za3bola:** Textureless surfaces starve feature methods. Fast motion blurs the image and breaks both matching and brightness constancy. Rolling shutter means different rows of the image were captured at different times, so a single pose per frame is already a lie. Sudden exposure changes, flickering lights, and reflective surfaces all violate the assumptions. Moving people and vehicles inject points that do not belong to the static map. And pure rotation gives no parallax, so depth is unobservable no matter how good the tracking looks. Calibration sits underneath everything. If the focal length or the distortion model is slightly wrong, bundle adjustment will happily bend the world to compensate, and the map will be systematically distorted while the residuals look fine.

**Alex:** And yet, despite that list, cameras won a huge share of real deployments.

**Za3bola:** Because they are cheap, light, passive, and information rich. A camera sees semantics, signs, people, and texture that a range sensor never will. The modern direction is fusion. Visual inertial odometry pairs the camera with an inertial measurement unit, which fixes scale, bridges brief visual dropouts, and gives metric acceleration. That is Chapter Eleven's territory. Learned features and learned depth priors, which arrive in Chapter Thirteen, attack the textureless and low light weaknesses directly. But the geometric core, bearings, reprojection, triangulation, and bundle adjustment, remains the skeleton that learning is hung on.

**Alex:** So the one sentence version?

**Za3bola:** A camera measures directions, not distances, and visual SLAM is the machinery, features or direct alignment, keyframes, bundle adjustment, and loop closure, that turns enough directions from enough viewpoints into a metric map, while respecting the hard limits geometry imposes, scale for one camera and quadratic depth uncertainty for two. Next time, Chapter Eight swaps the camera for a laser scanner, and the measurement becomes almost the opposite, precise range with sparse, textureless points. Try the stereo demo on the website before then. Drag the point away from the cameras and watch the depth uncertainty grow faster than the distance. That curve explains a remarkable amount of real system design.
