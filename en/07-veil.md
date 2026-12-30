# 07 · Tracking stars on a skeletal mesh veil

[简体中文](../07-veil.md) · [Contents](README.md)

The initial stars traveled aft on straight paths. They aligned with the stretched veil but separated from its surface as the fabric swung sideways.

## Trajectory sampling in V5.8

Calculate progress along the veil separately from its surface position in the current frame. Pin both roots and assign each vertex a longitudinal parameter from 0 at the root to 1 at the tip. Preserve this parameter when adjusting the front width or opening angle. Sample the two strips separately to avoid picking up vertices from the opposite side near the roots.

The mesh uses 18 bone tracks. Each frame, sample the skinned vertices at 64 positions per side. Weighted averages of nearby vertices give two centerlines that deform with the fabric.

The stars form 28 clusters with tracks alternating between sides. Each cluster interpolates between adjacent samples using its normalized progress.

`age = ((frame + offset) % period) / period`

Toward the tip, increase lateral spread and reduce cluster scale. Reset progress to the root only after the cluster disappears. The veil animation continues uninterrupted.

At 30 fps the staggered clusters use periods of 120 and 180 frames. Both repeat at frame 360, giving 361 samples including frame 0. Longer periods reduce drift speed and require recalculating the common cycle. Record a full 12 seconds for this version and inspect cluster resets and the loop seam.

## Opacity and distant views

The final material retains the original colors and fades along the veil. Ordered 4×4 dithering converts opacity into the fraction of pixels passing the alpha test. The grid is visible up close and may shimmer at a distance. For a solid white veil, check the sampled alpha and UV region, then inspect back faces. Verify the fabric, clusters and skeletal animation together across LOD changes.

---

[Previous](06-lod.md) · [Contents](README.md) · [Next](08-fittings.md)
