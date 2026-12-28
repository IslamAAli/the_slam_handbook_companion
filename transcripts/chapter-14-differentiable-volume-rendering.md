# Chapter 14 — Differentiable Volume Rendering: The Map That Renders Itself

*SLAM Handbook Companion · 8 min 29 s · Hosted by Za3bola and Alex (AI voices)*
*[Listen and try the interactive demo](https://islamaali.github.io/the_slam_handbook_companion/#ch14) · [All transcripts](README.md)*

---

**Za3bola:** Welcome back to the SLAM Handbook Companion. I am Za3bola, and today we reach Chapter Fourteen, map representations with differentiable volume rendering.

**Alex:** And I am Alex. So far, our maps have mostly been things we could point at. Landmarks with coordinates. Voxels with occupancy. A signed distance field with a surface hiding at zero. Today the map becomes something stranger. It becomes a function that can render what a camera should see.

**Za3bola:** That is the core move. Instead of storing geometry directly, we store a field. Give the field a position in space, and perhaps a viewing direction, and it answers two questions. How much stuff is here, usually called density, and what colour does that stuff appear to be from this direction?

**Alex:** Neural radiance fields, or NeRFs, made that idea famous, with a neural network playing the role of the field. But the network is only one possible container. The same field can live in a voxel grid, in a hash table of learned features, or in a cloud of three dimensional Gaussians, each with its own position, shape, opacity, and colour.

**Za3bola:** To turn that field into an image, we render. For each pixel, we march a ray out from the camera and sample the field along it. Every sample contributes some colour, weighted by how opaque it is and by how much light from behind it can still reach the camera.

**Alex:** That weighting is alpha compositing, and it is worth slowing down for, because it is where geometry quietly turns into appearance. Each sample has an opacity, computed from its density and the length of the little segment it represents. The ray also carries a transmittance, which starts at one and shrinks every time the ray passes through something opaque.

**Za3bola:** So a sample only matters if two things are true. It has to be substantial itself, and nothing in front of it has already blocked the view. A dense wall near the camera hides everything behind it, exactly as it should. A wisp of fog barely dims what is behind it.

**Alex:** Today's interactive demo isolates that bargain. A ray crosses a uniform slab of material between two and three metres from the camera, with a background at six metres, and you control the density of the slab. At a density of zero point five per metre, the slab's total opacity is only about thirty nine percent, so most of the background still shows through.

**Za3bola:** Push the density to two per metre and the opacity rises to about eighty six percent. At five per metre it is over ninety nine percent, and for practical purposes the slab is a solid wall. Notice that opacity saturates. Doubling an already large density changes the image very little, which also means the image stops telling you much about exactly how dense that region is.

**Alex:** The demo also shows the rendered depth, and here there is a trap. Rendered depth is usually an expected depth, an average over where the ray might have terminated. At the low density setting, that expectation is about four point six metres, which is neither the slab nor the background. It is a phantom depth floating in empty space.

**Za3bola:** That matters for a robot. A planner does not want the average of a wall and the room behind it. It wants to know where the wall is, and how sure we are. A beautiful rendered image can hide a depth estimate that no physical surface actually occupies, especially when the field is uncertain and spreads density along the ray instead of committing to a surface.

**Alex:** Now, why make the rendering differentiable? Because then the difference between the rendered image and the real image becomes a training signal. If a pixel renders too dark, gradients flow back through the compositing, into the density and colour of the samples along that ray, and tell the map how to change.

**Za3bola:** And the gradients do not stop at the map. They can flow into the camera pose as well. If the rendered view is shifted relative to the observed view, the pose can be nudged until the two agree. Mapping and tracking become two ends of the same optimization, which is why this chapter follows naturally from differentiable optimization in Chapter Four.

**Alex:** That joint optimization is the promise for SLAM. The map is no longer just a record of where things are. It is a predictive model of what the sensors should see, and every new image either confirms the model or corrects it, pixel by pixel, including in places where classical feature detectors find nothing to hold on to.

**Za3bola:** But SLAM is not the setting these methods were born in. Classic neural rendering assumes the camera poses are already known, the scene sits still, and you may train for as long as you like. SLAM gives you none of that. Poses are unknown, images arrive one at a time, and the robot needs an answer now, not after an offline training run.

**Alex:** So the engineering is mostly about speed and locality. Explicit grids and hash encodings replace the big network so the field can update in seconds rather than hours. Gaussian splatting goes further, turning rendering into fast rasterization of explicit primitives that can be added where detail is missing and pruned where they are not needed.

**Za3bola:** Each representation makes its own bargain. A neural field is compact and smooth, but slow to query and awkward to edit. A grid is fast and local, but memory hungry, which should sound familiar from the dense maps of Chapter Five. Gaussians render beautifully and quickly, but a pile of soft ellipsoids is not automatically a map a planner can query for free space and collision distance.

**Alex:** There is a deeper ambiguity too, and it connects back to observability in Chapter Six. Many different fields can render nearly the same images from the viewpoints you happened to visit. Density can smear along rays, surfaces can bend while colour compensates, and view dependent colour can paint over geometric mistakes, at least until the robot looks from somewhere new.

**Za3bola:** That is why practical systems lean on regularizers and priors, the subject of Chapter Thirteen. Depth measurements, even sparse or learned ones, anchor the field. Penalties discourage fog and floating blobs. And many systems keep a classical tracking front end, letting volume rendering do the mapping while proven geometry keeps the poses honest.

**Alex:** Loop closure is another honest difficulty. In a pose graph, correcting drift means moving keyframes and landmarks, and the map follows. In a continuous field, the map is one entangled function. Bending it to match a corrected trajectory, without tearing the appearance apart, usually means submaps, deformation fields, or retraining, none of them free.

**Za3bola:** And when the robot finally needs geometry, someone has to extract it. Threshold the density and you get a surface, but density is not a calibrated probability of occupancy, so the threshold is a choice, not a fact. Render depth and you inherit the phantom average from the demo. The representation that is best for looking like the world is not automatically best for acting in it.

**Alex:** None of that diminishes the idea. Differentiable volume rendering gives SLAM a map that can be checked against every pixel, that fills in appearance where features are absent, and that unifies mapping with the photometric error we actually measure. It is analysis by synthesis, taken seriously.

**Za3bola:** The discipline is to remember what the map is. A field optimized to render well is evidence about geometry, not geometry itself. Keep the density honest with depth and regularization, distrust expected depth when the ray is undecided, and ask what your planner needs before choosing the representation.

**Alex:** Next time, Chapter Fifteen confronts the assumption underneath almost everything so far, that the world holds still, with dynamic and deformable SLAM. Until then, try the demo. Lower the density, and watch the rendered depth drift into empty space between the slab and the background.
