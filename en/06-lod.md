# 06 · Ribbon visibility across hull LODs

[简体中文](../06-lod.md) · [Contents](README.md)

Entire side ribbons disappeared when zooming out and at some angles during a camera orbit. The bow wings added later remained visible under the same conditions.

The initial hypothesis was that the parent hull section rendered only at close range. Two ribbon pairs on Bow provided a controlled comparison. All five tests changed only the long pair, `Ribbon_Mediem_1` and its mirror, leaving the short pair unchanged. Mediem retains the project spelling.

| Between V6.4 and V6.5 | Long pair export | Seen in battle |
|---|---|---|
| 01 | Separate group in L0 only | Gone at range |
| 02 | Reference it in L1 too | Visible at medium range, gone farther out |
| 03 | Extend to L2 | Close to 02. Other parts still disappeared |
| 04 | All four levels reference the same group | No further improvement |
| 05 | Distinct names, RenderSets, vertex ranges and index ranges per level | Long pair stayed visible throughout the tested views. Short pair still vanished |

The two pairs on Bow behaved differently in test 05. Hiding the entire parent alone cannot explain this difference. V6.5 applied the same LOD layout to the other ribbons, halo and mast veil. In-game tests confirmed normal visibility for those parts.

## Findings and limits

Each level in 05 used 24,214 vertices and 34,000 triangles. Bounds and materials remained unchanged. Group names and buffer ranges changed together, so their individual necessity remains unknown. The running lights already showed a bounds discrepancy of about 0.02652 in both L0 and L1 in the working baseline.

An orbit may change camera distance as well as viewing angle. The replay lacked live LOD data and a camera track, so the exact switching frame remains unknown. Aiming range cannot substitute for camera distance.

To investigate further, move the object from screen center toward the edge and compare mesh extents and recorded bounds in the same space. Compare open water with a view obstructed by the bridge to assess occlusion. If only one side of a thin sheet disappears, check mirrored winding and backface culling first.

The distant levels retained full geometry for comparison. A follow-up test could keep 05 as a baseline, simplify only the farthest level, verify that the maximum local index is below the group vertex count and inspect the silhouette across repeated LOD changes.

---

[Previous](05-turrets.md) · [Contents](README.md) · [Next](07-veil.md)
