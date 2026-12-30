# 04 · Hull texture patches and longitudinal light animation

[简体中文](../04-flow.md) · [Contents](README.md)

A vertical striped patch remained below the railing with the animation disabled. A separate rectangular highlight moved along the hull only during playback. The investigation examined the patch UVs and the emission mask separately.

## Locating the stationary stripes

Despite the MidFront suffix, `Bow_patch_MidFrontShape` belongs to Bow. Its texture layout differed from the adjacent hull surface. Temporarily assigning a solid color to the candidate group allows its coverage to be checked against the striped area.

After checking the vertex format, V6.0 remapped the vertical UV coordinate on the group's 539 vertices and aligned both the material reference and identifier with `SilkHull.mfm`. The patch geometry remained intact. The vertex count applies to this export only.

## Phase and emission coverage

The emission mask defines where light can appear. The phase map records each pixel's longitudinal position on the hull. Rotated and flipped UV islands prevent the texture's horizontal coordinate from representing this position directly.

Rasterize the mesh triangles in UV space, interpolate the longitudinal coordinate inside each triangle and extend nearby valid values into the padding. This material stores phase in the AO texture's blue channel. Stripe segments at the same longitudinal position can then reach peak brightness together even when separated in the atlas.

`brightness ≈ line mask × periodic brightness(longitudinal phase − time × speed)`

This expression illustrates the relationship. V6.0 used `emissionAnimationMode=1` and removed `animMap` and `animScale`. The V6.1 main material used `emissivePower=0.32`, `animEmissionPower=12` and `maskSmooth=9`. Other shaders may assign channels differently.

To reverse travel, change either the phase direction or the sign of the speed. Record a full cycle with exposure locked and compare the arrival times of the same peak at the bow, midships and stern.

---

[Previous](03-dds.md) · [Contents](README.md) · [Next](05-turrets.md)
