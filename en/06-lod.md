# 06 · Two ribbons on Bow, only one left on screen

[简体中文](../06-lod.md) · [Contents](README.md)

Zooming out made the side ribbons disappear as a group. Sometimes they'd pop back halfway through an orbit. The wings I'd added last stayed visible the whole time.

I suspected the hull section carrying the ribbons only drew at close range. Bow happened to have a long pair and a short pair. For the next five builds I changed only the long pair, `Ribbon_Mediem_1` and its mirror. That's how “Mediem” is spelled in the files.

| Between V6.4 and V6.5 | Long pair export | Seen in battle |
|---|---|---|
| 01 | Separate group in L0 only | Gone at range |
| 02 | Reference it in L1 too | Visible at medium range, gone farther out |
| 03 | Extend to L2 | Close to 02. Other parts still disappeared |
| 04 | All four levels reference the same group | No further improvement |
| 05 | Distinct names, RenderSets, vertex ranges and index ranges per level | Long pair stayed visible throughout the tested views. Short pair still vanished |

The useful moment in 05 was when the short pair vanished. I could still see the long pair right beside it on Bow. Hiding the entire parent section wouldn't explain that. I applied the same layout to the remaining ribbons, halo and mast veil. They stayed visible in the V6.5 battle test.

## What did 05 actually settle?

Each level used the same shape, 24,214 vertices and 34,000 triangles. I left the bounds and materials alone. I split names and buffer ranges together, so I can't tell you which change alone would have worked. The running lights had a bounds discrepancy of about 0.02652 in both L0 and L1 even in the working baseline.

An orbit can also bring the camera closer to the ship or farther away. I had no live LOD readout or camera track to tell me exactly when a switch occurred. The range to the point of aim won't give you camera distance either.

For a similar fault, move the part from screen center toward the edge and compare the mesh and recorded bounds in the same coordinate space. Compare an unobstructed view against one behind the bridge to test occlusion. If only one face of a thin sheet vanishes, check mirrored winding and backface culling first.

I kept full geometry at long range to make the comparison easier. To save space I'd keep 05 as a reference, decimate only the farthest level, check that its largest local index is below its vertex count and cross the switch distance repeatedly to look for a jump in silhouette.

---

[Previous](05-turrets.md) · [Contents](README.md) · [Next](07-veil.md)
