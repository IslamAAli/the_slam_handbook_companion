# Chapter 5 — Dense Maps: Every Voxel Earns Its Place

*SLAM Handbook Companion · 7 min 47 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch5) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to our walk through the SLAM Handbook. Today is Chapter Five, dense map representation. So far our maps have mostly been poses and landmarks. Today we ask what happens when the map has to describe the whole surface of the world.

**Alex:** What is wrong with landmarks? A few thousand good corners can localize a robot beautifully.

**Za3bola:** They can, and that is exactly the point. A sparse map is built for the robot's own estimation problem. It keeps just enough structure to answer, where am I. But the moment someone asks, can I drive through here, how far is that wall, or what does this room actually look like, sparse landmarks are silent. Between the landmarks, the map says nothing at all.

**Alex:** So a dense map fills in the gaps. What does it actually store?

**Za3bola:** It depends on the representation, and choosing one is the real subject of this chapter. The simplest is a point cloud, a big pile of measured points. Easy to accumulate, awkward to query. Is this spot free, or just unobserved? A point cloud cannot easily tell you. There is no explicit free space, only an absence of points.

**Alex:** Which is dangerous for planning, because unobserved and empty look identical.

**Za3bola:** Exactly. So the classic answer is an occupancy grid, extended to three dimensions as voxels. Space is divided into little cubes, and each one stores a probability of being occupied. A depth ray votes along its length. Cells it passes through become more likely free, and the cell where it lands becomes more likely occupied.

**Alex:** And those votes accumulate in log odds, so updating is just adding numbers.

**Za3bola:** Right, and that additive trick is why occupancy mapping scales. But there is a memory problem, and this is where the interactive card from last week comes in. Take a ten by ten by three metre volume at four bytes a voxel. With two centimetre voxels, that dense grid costs one hundred and fifty megabytes. Halve the voxel to one centimetre and you pay eight times more, one point two gigabytes, because memory grows with the inverse cube of the resolution.

**Alex:** And the card showed the other side of the bargain. Coarsen the voxels and the four centimetre chair leg simply disappears.

**Za3bola:** That is the fundamental tension. Resolution buys you thin structures and accurate surfaces. It costs you memory, update time, and bandwidth, all cubically. So practical systems cheat the cube. OctoMap stores the grid as an octree, splitting space only where detail exists, and collapsing uniform free or occupied regions into single nodes. Most of a room is empty air, so most of the tree never gets built.

**Alex:** But occupancy is still a blunt instrument. A voxel is occupied or not. Real surfaces are smooth.

**Za3bola:** Which motivates the truncated signed distance field, the T S D F, used by systems like KinectFusion and Voxblox. Instead of a probability, each voxel stores its signed distance to the nearest surface, positive in free space, negative inside objects, and clipped beyond a truncation band near the surface. New depth frames fuse into the field by weighted averaging.

**Alex:** And the surface itself is where the distance crosses zero.

**Za3bola:** Yes, and that gives you two gifts. First, you can extract a clean mesh with marching cubes. Second, the gradient of the field points away from the surface, which makes it wonderful for tracking, because aligning a new depth frame becomes a matter of sliding points down the distance field. The truncation is the compromise. Far from surfaces the field says nothing precise, which keeps updates local and cheap.

**Alex:** Planners, though, want distance everywhere, not just near walls. How far am I from the nearest obstacle, at any point I might drive through?

**Za3bola:** That is the Euclidean signed distance field, the E S D F. Voxblox can compute it from the T S D F, propagating distances outward through free space. It is more expensive to maintain, but it turns collision checking into a lookup, and it gives gradient-based planners a smooth cost that pushes trajectories away from obstacles. Notice the pattern. Each representation is really a decision about which questions should be cheap to answer.

**Alex:** There are other families too. Surfels, meshes, and now neural fields and Gaussian splats.

**Za3bola:** Surfels are little oriented discs on surfaces, each with a location, a normal, and a radius, fused incrementally as new views arrive. They are memory-efficient and render well, but reasoning about free space is harder. Meshes are compact and planner-friendly once built, but updating a mesh online, frame after frame, is genuinely awkward. And the learned representations get their own chapter later, so we will just note the split: neural fields trade explicit geometry for a continuous, differentiable one, while Gaussian splatting stays explicit, more like a cloud of soft, surfel-like primitives, with real questions about what counts as free space.

**Alex:** Let me push on the hard parts. What breaks dense mapping in practice?

**Za3bola:** Three things. First, pose error. A dense map bakes every pose mistake into the geometry, so a few centimetres of drift becomes doubled walls and smeared surfaces. Worse, when a loop closure later corrects the trajectory, the dense map does not automatically follow. Systems handle this with submaps, small local dense maps attached to keyframe poses, which can be repositioned when the pose graph updates, then reintegrated.

**Alex:** So the dense map inherits the factor graph's corrections, piece by piece.

**Za3bola:** Exactly, which ties this chapter back to Chapter One. Second, dynamics. A person standing in a doorway gets fused into the map, then walks away, and leaves a ghost in an occupancy map. Explicit occupancy fusion assumes a static world, so moving objects need detection, decay, or explicit removal there. A T S D F is kinder here: its free-space updates typically erase the leftovers once the person has moved on. Either way, you do not want your planner swerving around people who left an hour ago.

**Alex:** And third?

**Za3bola:** The unknown. A good dense map must distinguish three states, occupied, free, and never observed, and planners must treat the third honestly. Treating unknown as free is how robots drive into unmapped glass. Treating it as occupied is how they refuse to explore. That single design choice shapes the whole behaviour of the system.

**Alex:** So if I had to compress the chapter into one idea?

**Za3bola:** A sparse map serves estimation. A dense map serves action. It exists so the robot can plan, avoid, grasp, and explain. And every dense representation, voxel, octree, distance field, surfel, or mesh, is a bargain between resolution, memory, update cost, and which questions you need answered fast. Choose the bargain for the job, keep the unknown honest, and remember the map is only ever as true as the poses that built it.

**Alex:** Next time, Chapter Six, the theoretical properties underneath all of this. See you then.
