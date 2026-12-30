# 04 · Two rectangles on the hull. Only one moved.

[简体中文](../04-flow.md) · [Contents](README.md)

With the animation paused, a striped rectangle stayed under the railing. The other one only showed up during playback. It looked as if someone was sweeping a square lamp down the side of the ship.

## The 539 vertices under the railing

The patch was called `Bow_patch_MidFrontShape`. The second half of that name points you toward MidFront. The patch actually lives in Bow and sampled a different texture layout from the surrounding hull.

A quick way to check a suspect group is to give it a temporary solid color. If the rectangle changes with it, you've found the right range. In V6.0 I checked the vertex format, remapped the vertical UV coordinate on those 539 vertices and matched both the material reference and identifier to `SilkHull.mfm`. The patch stayed on the ship. That count belongs to this particular export.

## Keeping the pulse inside the painted lines

An emission mask tells me whether a pixel can light up. To move a pulse I also need to know how far that pixel is from the bow. The islands have been turned and flipped to save space. The left side of the atlas might well be the stern.

I rasterized the triangles in UV space, interpolated the ship's longitudinal coordinate across each triangle and extended nearby valid values into the padding. This material stores the resulting phase map in the blue channel of the AO texture. Lines half an atlas apart can light up together if they meet on the hull.

`brightness ≈ line mask × periodic brightness(longitudinal phase − time × speed)`

That's a sketch of the idea. V6.0 used `emissionAnimationMode=1` and dropped the old `animMap` and `animScale`. In V6.1 the main material had `emissivePower=0.32`, `animEmissionPower=12` and `maskSmooth=9`. Check the channel assignments before trying this on another shader.

I also had the pulse running backwards once. Reverse either the phase or the speed, just one. Lock exposure, record a full cycle and follow a single crest past the bow, midships and stern.

---

[Previous](03-dds.md) · [Contents](README.md) · [Next](05-turrets.md)
