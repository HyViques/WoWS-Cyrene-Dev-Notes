# 13 · Stern wake emitter placement and animation tests

[简体中文](../13-wake.md) · [Contents](README.md)

The initial wake concentrated particles along the stern centerline. Changing their color left the trail substantially narrower than the spreading white foam.

A top-down screenshot provided the outline for a fan of emitters widening aft. The stock foam remains visible beneath stars emitted from the stern and outer ribbons. The two effects overlap visually. During a turn, the anchors follow the ship while existing foam remains along the earlier track, so their paths may diverge.

## Anchor and sequence references

Start with `ASB301_Rhode_Island_1952_Stern.model` under `ASB720_Rhode_Island/ship` and trace the skeleton and animation references separately.

- Follow visual to `RI_Foam_00` in the stern skeleton. Its `transform/row3` reads `-0.046 0.190 -8.040 1` in local model coordinates. These values cannot be read directly as meters.
- Follow animations to `Cyrene_RI_Wake206.ssm` and then `Cyrene_RI_Wake206.seq`. The attach track on `Glint_00` references `Root|RI_Foam_00`.

Mirror each pair by reversing the sign of X while retaining Y and Z. Compare heights from astern and check hull occlusion from above.

| 20A3 nodes | Count | Placement |
|---|---:|---|
| 00–15 | 16 | Eight pairs near the stern, staggered vertically and fore and aft |
| 16–23 | 8 | Four pairs fanning out from absolute X 0.731 to 1.076 as Z goes from −8.31 to −9.91 |
| 24–31 | 8 | Four along the curved tip of each outer ribbon |
| 32–39 | 8 | Four more per lower edge to fill a gap visible from the side |

The first 24 emitters start at `(index × 0.11371) % 0.73` seconds. Points 16–23 also use position tracks with opposite lateral offsets on each side, moving the emitters back and forth along diagonals. These tracks control where new particles appear. They do not establish lateral acceleration after emission.

## Placement inside the ribbons

Slice the `RI_Side` mesh at selected Z values in LOD0–3. Mirror both sides onto the same half-axis and locate the outermost X. For the curved tip, move inward 0.045 and use the midpoint between the upper and lower intersections. For the lower edge, move inward 0.070 and upward 0.034 from the lower intersection of the selected layer. On folded sections, averaging all intersections can place an anchor between layers.

The script compared cross sections across all four levels. The anchors remain on the stern skeleton. Any future ribbon deformation requires a new check that the edges still conceal the emitters.

## File inspection and in-game tests

In 20A3, 40 distinct anchors matched 40 attach references. Of these, 32 use `particles/env_seq_fireworks_trail.xml` with adjustments to Ch0, 1, 2, 3 and 5. The other 8 use `particles/env_crystal_sparks.xml` with adjustments to Ch0–2. The palette combines predominantly white lights with pale pink, lavender and ice blue. When changing presets, check channel assignments and inspect particle shape at close range.

The 24-point stern layout was tested underway. The final lower-edge additions received offline checks only. Early build F showed no visible effect and G remained active continuously. The 20A3 action loops a 3600-second sequence. The only declared trigger is `no_action`. A speed signal that enables emission only during forward travel remains unconfirmed.

For a repeat test, exclude older Stardrift files and compare the same snow-free replay with the star layer enabled and disabled. Record stops, forward motion, turns and reverse. Check that white foam remains and distinguish new emission after stopping from particles still fading out.

---

[Previous](12-release.md) · [Contents](README.md) · [Next](14-muzzle.md)
