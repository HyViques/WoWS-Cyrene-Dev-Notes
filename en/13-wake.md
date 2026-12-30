# 13 · Spreading out the string of pearls behind the stern

[简体中文](../13-wake.md) · [Contents](README.md)

The first visible trail looked like a string of white pearls. I changed the color and got a string of pink pearls. From dead astern I could see the foam spreading to either side while the stars crowded the center.

I drew a widening fan over a top-down screenshot and laid out emission points to match. The stock foam stayed in place. Stars emerge below the stern and the large ribbons and overlap the foam in the camera view. Watch a turn and you'll see the difference. The anchors turn with the ship while the foam already on the water traces a different curve.

## Following star zero

Open `ASB301_Rhode_Island_1952_Stern.model` under `ASB720_Rhode_Island/ship`. There are two paths to follow.

- Follow visual to the stern skeleton and find `RI_Foam_00`. Its `transform/row3` reads `-0.046 0.190 -8.040 1`. Those are local model coordinates. Don't read them as meters.
- Follow animations to `Cyrene_RI_Wake206.ssm` and then `Cyrene_RI_Wake206.seq`. The attach track on `Glint_00` reads `Root|RI_Foam_00`. I check that the names match before touching the colors.

For the opposite side I reverse just the sign of X. I check the heights from astern, then look down from above to see if the hull swallows either point.

| 20A3 nodes | Count | Placement |
|---|---:|---|
| 00–15 | 16 | Eight pairs near the stern, staggered vertically and fore and aft |
| 16–23 | 8 | Four pairs fanning out from absolute X 0.731 to 1.076 as Z goes from −8.31 to −9.91 |
| 24–31 | 8 | Four along the curved tip of each outer ribbon |
| 32–39 | 8 | Four more per lower edge to fill a gap visible from the side |

The first 24 start at `(index × 0.11371) % 0.73` seconds. Points 16–23 also have position tracks. The lateral offsets have opposite signs, moving the birth positions back and forth on diagonals. That controls where the next star appears. The track alone tells us nothing about lateral acceleration after emission.

## Hiding the emitters inside the ribbons

I sliced `RI_Side` at each target Z in LOD0–3. I mirrored the two sides onto the same half-axis and found the outermost X. For the curved tip I stepped inward 0.045 and took the midpoint between the upper and lower intersections. For the lower edge I stepped in 0.070 and went up 0.034 from the lower intersection of the selected layer. Averaging every hit on a folded section can leave the emitter hovering between two layers.

The script compared the sections across all four levels. These points still belong to the stern skeleton. If I ever animate the large ribbons, I'll have to check whether the emitters peek through.

Reading back 20A3 gave me 40 distinct anchors, each with a matching attach reference. I used `particles/env_seq_fireworks_trail.xml` for 32, adjusting Ch0, 1, 2, 3 and 5. The other eight use `particles/env_crystal_sparks.xml` with only Ch0–2 adjusted. The main lights lean white with pale pink, lavender and ice blue in between. Check the channels again for other presets. A bright dot at range might still look round up close.

## The stop test is still open

I liked the 24-point version underway. The last lower-edge additions only had an offline check. Early build F showed nothing and G stayed lit. In 20A3 the action loops a 3600-second sequence and the only declared trigger is `no_action`. I haven't found a speed signal that enables it only when moving ahead.

For a retest I'd rule out the older Stardrift files, pick a map without snow and run the same replay with and without the stars. Keep the stop, acceleration, turn and reverse in frame. With the foam visible in both runs, watch for new stars after the ship stops.

---

[Previous](12-release.md) · [Contents](README.md) · [Next](14-muzzle.md)
