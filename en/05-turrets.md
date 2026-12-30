# 05 · Jagged highlights on the turret sides

[简体中文](../05-turrets.md) · [Contents](README.md)

Once the red turrets were fixed, I could see a second problem. The side panels still had plenty of detail, yet the two glowing diagonals looked like staircases, especially on the secondaries.

Upscaling the old image enlarged the steps too. In V6.6 I worked on just the color and emission textures for the `AGM069` mains and `AGS011` secondaries. I isolated the side UVs and redrew the edges of the stripes, leaving the mechanical details alone.

If the stripe clips a corner of a pixel, give it a fraction of the brightness. One way to estimate that coverage is to use the signed distance from the pixel center to the edge, approaching 1 inside and 0 outside. I use the same boundary for color and emission, with a slightly narrower glowing core. Otherwise the stripe can look clean in daylight and grow teeth again at night.

I exported these textures at 2048 × 2048, uncompressed with full mip chains. At RGBA8 that's 16 MiB for the top level, about 21.3 MiB with mips, or 85.3 MiB for four textures. Those are unpacked sizes. I didn't measure VRAM use. For a lighter build I'd compare a compressed copy at the same resolution first.

I start close, pull back slowly, then train the turret until I'm looking along the side at a grazing angle. If the stripe breaks up only at a distance, check how much width survives in each mip. If the silhouette itself has a kink, open the mesh in Blender.

---

[Previous](04-flow.md) · [Contents](README.md) · [Next](06-lod.md)
