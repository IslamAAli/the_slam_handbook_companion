# Chapter 15 — Dynamic and Deformable SLAM: When the World Won’t Sit Still

*SLAM Handbook Companion · 8 min 34 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch15) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to the SLAM Handbook Companion. I am Za3bola, and today we reach Chapter Fifteen, dynamic and deformable SLAM.

**Alex:** And I am Alex. Almost everything in this series so far has rested on a polite fiction. The world holds still while the robot moves through it. Landmarks stay where we left them, walls keep their shape, and the only thing with a trajectory is us.

**Za3bola:** Real environments do not cooperate. People walk through the frame. Cars pull away from the curb. Doors swing, chairs get pushed, curtains breathe in the air conditioning, and a tree in the wind is less a landmark than a slow argument. This chapter asks what SLAM should do when the map itself refuses to sit still.

**Alex:** It helps to separate two different problems that often share a name. A dynamic object moves as a rigid whole, like a pedestrian or a forklift. A deformable object changes shape, like a person bending, a cloth draping, or soft tissue under a surgical camera. The first needs a trajectory. The second needs a trajectory for every part of it.

**Za3bola:** Start with why motion hurts at all. Visual and LiDAR odometry work by explaining the change between two observations as camera motion through a static scene. If some of the points moved on their own, the estimator has to decide how much of the apparent change belongs to the robot and how much belongs to the world. Get that attribution wrong, and the robot hallucinates motion it never made.

**Alex:** Today's interactive demo makes that concrete with the simplest possible estimator. Imagine tracked points over one second. The static points report zero displacement, while a fraction of the points sit on a person walking at one point four metres per second. If twenty percent of your points are on that person, a naive average of all the displacements is biased by zero point two eight metres. The estimator thinks the world slid, so it corrects the robot by that much.

**Za3bola:** Now take the median instead of the average, which is the spirit of the robust methods from Chapter Three. At twenty percent contamination, the median displacement is still exactly zero, because most points are static. Robust estimation does not need to know which points are moving. It only needs them to be outvoted.

**Alex:** But watch the slider cross fifty percent. Once most of your points ride on the moving person, the median flips to the person's full displacement, one point four metres, and now the static background looks like the outlier. That is the breakdown point, and it is not a software bug. With no other information, a majority moving coherently is indistinguishable from the camera moving the other way.

**Za3bola:** That ambiguity is the deep issue. Motion segmentation, deciding which points move together and which belong to the static background, is entangled with estimating the camera motion itself. You need the camera motion to tell what moved, and you need to know what moved to estimate the camera motion. Practical systems break the circle with priors, semantics, depth, inertial sensing, or the assumption that the largest rigid motion is the background.

**Alex:** Which brings us to the first broad strategy: remove the dynamics and map only what stays. Detect people and vehicles with a semantic segmentation network, the learned priors of Chapter Thirteen, mask those points out, and run classical SLAM on the remainder. In a busy street this can be the difference between a clean trajectory and a slow drift toward every passing bus.

**Za3bola:** Removal has limits, though. Semantics tells you what a thing is, not whether it is moving. A parked car is an excellent landmark and a moving chair is a terrible one, yet the labels say the opposite of what you need. Mask too aggressively and a crowded platform leaves you almost no points at all. And a map with the people erased is a strange thing to hand a planner, because the people are precisely what the planner must not hit.

**Alex:** So the second strategy is to model the dynamics instead of deleting them. Give each moving object its own state, a pose and a velocity, and let the factor graph from Chapter One estimate the robot and the objects together. The object becomes a small moving landmark constellation. Its points stop being outliers and start being measurements, and the system outputs not just a map, but a forecast of where things are heading.

**Za3bola:** That is object level SLAM, and it buys real things. A tracked vehicle constrains your pose even while it moves. Its predicted path feeds planning and collision avoidance. Its identity persists through occlusion, so the map remembers that this is the same delivery robot you saw a minute ago. The cost is data association, keeping measurements attached to the right object, and a state that grows with every actor in the scene.

**Alex:** Deformable SLAM pushes one step further. There is no single rigid transform for a bending arm or a rippling surface, so the map needs a warp, a field that says how each part of the surface has moved. A common trick is a deformation graph, a sparse set of control nodes, each with its own little rigid transform, blended smoothly over the surface. It is the continuous map idea from Chapter Fourteen, except now the field itself moves with time.

**Za3bola:** The regularizer that keeps that warp honest is usually some version of as rigid as possible. Neighbouring points should keep their distances, the surface should not stretch or tear without evidence, and the deformation should change smoothly in time. Without those priors the problem is hopelessly underdetermined, because a flexible enough warp can explain any image from almost any camera pose. That is observability again, Chapter Six, wearing a new costume.

**Alex:** Scene flow is the measurement side of the same coin. Instead of asking where a point projects in the next image, scene flow asks where the point itself went in three dimensions. Estimating it densely, often with learned priors, gives the deformation something to fit. But flow inherits every ambiguity of correspondence, and points that disappear behind an occluder have no destination to report.

**Za3bola:** There is also a slower kind of dynamics that is easy to forget. The world changes between visits. Furniture moves, construction progresses, seasons repaint the vegetation, and a map built last month quietly becomes a historical document. Lifelong SLAM has to decide what to keep, what to expire, and how quickly to trust new evidence over old. A ghost obstacle, remembered but no longer there, can block a corridor as effectively as a real wall.

**Alex:** So a mature system keeps several clocks running at once. A static layer for the structure that anchors localization. A dynamic layer for tracked actors with velocities and predictions. A deformable layer where shape itself is a state. And a notion of freshness, so that every part of the map knows when it was last seen and how much it should still be believed.

**Za3bola:** The evaluation has to change too. Trajectory error alone can look wonderful while the map smears every pedestrian into a comet trail. If the map will be used for planning, you should measure ghosting, stale obstacles, object tracking accuracy, and how the system behaves in the worst crowded minute, not just on average.

**Alex:** The lesson of this chapter is that stillness was never a property of the world. It was a modelling choice, and a very productive one. Dynamic and deformable SLAM is what happens when we relax that choice deliberately, deciding point by point and object by object what is allowed to move, and paying for the extra freedom with priors, semantics, and state.

**Za3bola:** Next time, Chapter Sixteen adds meaning to the map itself, with metric semantic SLAM. Until then, try the demo. Push the moving fraction past half, and watch the robust estimate flip sides. The estimator has not failed. It has simply believed the majority, and the majority walked away.
