# 05 · Antialiasing emissive stripes on turret sides

[简体中文](../05-turrets.md) · [Contents](README.md)

After the main turret colors were restored, two diagonal highlights still showed visible steps at close range, particularly on the secondary turrets. Surrounding panel details remained clear. Enlarging the existing texture preserved the steps.

V6.6 changed only the color and emission textures of the `AGM069` main guns and `AGS011` secondaries. The stripe boundaries were recalculated within the side-panel UVs while preserving mechanical details.

For pixels partially covered by a stripe, the signed distance from the pixel center to the boundary can approximate coverage. Coverage approaches 1 inside and 0 outside. Color and emission share the same outline, with a slightly narrower emissive core to reduce aliasing along bright edges.

The textures were exported at 2048 × 2048 without compression and with complete mip chains. At RGBA8 the top level occupies 16 MiB, a full chain about 21.3 MiB and four textures about 85.3 MiB. These are unpacked data sizes. Actual VRAM use was not measured. For a compression comparison, hold resolution constant and compare edge quality.

Inspect the stripes up close, zoom out gradually, then rotate the turret to a grazing angle. Breaks visible only at a distance warrant checking stripe width and coverage at each mip level. Angular changes in the silhouette itself warrant a mesh inspection in Blender.

---

[Previous](04-flow.md) · [Contents](README.md) · [Next](06-lod.md)
