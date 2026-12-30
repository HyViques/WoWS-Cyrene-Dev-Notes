# 07 · The veil swung left. The stars stayed put.

[简体中文](../07-veil.md) · [Contents](README.md)

My first stars traveled aft in a straight line. In the one frame where the veil stretched straight out, it looked perfect. Then the fabric swung away and left the stars hanging in midair.

I ended up asking two questions for each star. How far along the veil has it traveled? Where is that part of the veil in this frame?

## One cycle in V5.8

I pinned the roots and assigned vertices a position from 0 at the root to 1 at the tip. Those values survived widening the front and bringing the two strips closer together. I sampled each side separately. Near the roots it's easy to pick up vertices from the other strip.

First, 18 bone tracks move the fabric. Each frame I take the skinned vertices and sample 64 positions along each strip, using a weighted average of nearby vertices to find the center. That gives me two curves that swing with the fabric.

I grouped the stars into 28 tracks alternating between sides. Each cluster interpolates between adjacent samples using its own progress.

`age = ((frame + offset) % period) / period`

Toward the tip I let the clusters spread sideways and shrink out of sight before sending them back to the root. Only the cluster's progress resets. The veil keeps moving.

At 30 fps the two periods are 120 and 180 frames with staggered starts. They line up again at frame 360, giving 361 samples including frame 0. Longer periods slow the drift. Recalculate the common loop length if you change them. Watch all 12 seconds, especially the resets and the loop seam. A still is very good at hiding a one-frame jump.

## Those dots in the fabric are real

I kept the original colors, faded along the length and used ordered 4×4 dithering to turn opacity into a fraction of pixels passing the alpha test. You can see the grid up close and it can shimmer at range. If the veil looks solid white, check where the material samples alpha on the UVs and look at the back face. When zooming out I check that the fabric, clusters and bone motion all survive together.

---

[Previous](06-lod.md) · [Contents](README.md) · [Next](08-fittings.md)
