<a id="top"></a>

# Rhode Island · Building the Cyrene skin

[简体中文](../ALL.md) · [Contents](README.md)

While working on this ship I put propellers on the turrets, got a hazard sign over a funnel and mistook falling snow for my own star effect. These are my notes on how I got there, what I changed and what I still can't explain.

If parts vanish when you zoom out, start with [the five LOD tests in chapter 6](06-lod.md). For a wake of your own, see [the anchor layout in chapter 13](13-wake.md). I left [the gunfire experiment in chapter 14](14-muzzle.md) open when the turrets kept snapping forward. I'd love to hear about a working example.

I used World of Warships, WG Windows build `13699633`. Test labels repeat across chapters, so please include the chapter when referring to build 02 or J. Later clients may use different names and attachment points.

## Chapters

- [01 · The pattern broke when I turned the guns](#ch01)
- [02 · Why Rhode Island has two IDs in the same mod](#ch02)
- [03 · Red turrets, red catapults, one misleading clue](#ch03)
- [04 · Two rectangles on the hull. Only one moved.](#ch04)
- [05 · Jagged highlights on the turret sides](#ch05)
- [06 · Two ribbons on Bow, only one left on screen](#ch06)
- [07 · The veil swung left. The stars stayed put.](#ch07)
- [08 · Finding Rhode Island's pink radar on another ship](#ch08)
- [09 · Astern on the telegraph, exhaust still trailing aft](#ch09)
- [10 · A hazard sign over the forward funnel](#ch10)
- [11 · I liked the stars in 15.2. I shipped lilac exhaust.](#ch11)
- [12 · I installed 17C. Parts of 16C were still there.](#ch12)
- [13 · Spreading out the string of pearls behind the stern](#ch13)
- [14 · The shells went broadside. The turrets snapped forward.](#ch14)

<a id="ch01"></a>

## 01 · The pattern broke when I turned the guns

The first paint job looked fine from overhead. Down at deck level, the roof design disappeared behind the edge of the turret. All I could see was a slab of dark purple. Then I trained the guns outboard and the line I'd drawn across the deck and turret broke in two.

I gave each turret a short set of angled stripes of its own. I marked where a stripe crossed the roof edge, found the same point on the side UV island, then matched the width and direction on both sides of the seam. Now the design ends on the turret itself, wherever the guns point. On the secondaries I kept just one or two strokes.

### My first pass is numbers and arrows

I put the UV wireframe from Blender over the stock texture and numbered the islands I wasn't sure about. Beside each number I drew an arrow pointing toward the bow. On the other side of the ship a backwards number flags a possible mirror. The same number in two places is a reason to check for overlapping UVs. If both sides sample the same pixels, separate lettering will need separate UVs.

I zoomed out until the ship fit on screen before deciding which details to keep. The bridge and funnels already had plenty of railings and fittings. Leaving some pearl white around them made the pink and lavender feathers easier to follow from the forward guns to the stern. Thin highlights pick out the structure, with stars at a few bends.

One detail matters later when the lights go on. The feathers point forward. The light travels aft.

[Back to contents](#top)

<a id="ch02"></a>

## 02 · Why Rhode Island has two IDs in the same mod

The registration call reads `contentSdk.registerShipMod('ASB720_Rhode_Island')`. Open the hull folder and you'll find `ASB301_Rhode_Island_1952` everywhere. I kept both. The [Content SDK](https://github.com/wgmods/Mods-API-Documentation/blob/main/docs/PythonAPI/contentSDK.md) uses the first to identify the ship. The second belongs to the hull resources. A global rename would break working references. Registering the ship tells me nothing about whether a new particle effect will load.

Here's the lookup table I use. If the veil goes missing, I can open MidBack without searching the whole ship for “Ribbon”.

| Section | Decorations | What I check |
|---|---|---|
| Bow | Wings and two forward ribbon pairs | Centerline, mirrored winding, distant LODs |
| MidFront | Long amidships ribbons and visible halo | Hidden back faces exported twice |
| MidBack | Mast veil and stars | Skin weights, bone names, tracks |
| Stern | Aft ribbons and wake | Which way is aft, where the anchors sit |

### Keeping the object in place

In Blender I save the object's world matrix, change its parent, then restore the matrix. For a static mesh I convert vertices into the ship section's space after matching axes and units.

`section vertex = inverse(section world matrix) × object world matrix × local vertex`

Once that's baked into the vertices, applying the parent transform again moves the mesh twice. The rigged veil also needs a check of its bind pose and weights.

The highlights on the side ribbons used to look serrated. On a copy I checked non-manifold edges and holes, compared determinant signs, winding, normals and UVs across the mirror, then tried smooth shading and one subdivision level. Some openings in the veil and wings belong there. I compare the outline, vertex count and seams before applying modifiers.

If a part goes missing in game, I start with its RenderSet at the affected LOD in the `.visual`. I follow the node to the vertex and index ranges in the `.geometry`, then check the `.mfm` and textures. For moving parts I also look up the state machine and sequence. Swinging a turret around is a quick way to see what an attachment is really following.

[Back to contents](#top)

<a id="ch03"></a>

## 03 · Red turrets, red catapults, one misleading clue

The main turrets turned red. So did the aircraft catapults aft. Both rotate, which sent me looking for special handling for rotating parts. A more useful question turned out to be whether I could take the DDS named by the material out of its original folder and still decode the full image.

The V5.9 script found `QHDD` at zero-based byte offsets 36–39 in some DDS files. Some of the largest mip levels lived in separate files with the same base name. Copying just the main file into Rhode Island's folder could leave those levels behind. Clearing four bytes wouldn't bring the pixels back.

I followed each material path, checked the pixel format and DX10 header, assembled matching levels from largest to smallest, then updated the dimensions and mip count. I reopened the result in a decoder. For these block-compressed textures I could also check the size by hand.

`bytes per level = max(1, ceil(w/4)) × max(1, ceil(h/4)) × bytes per block`

BC1 uses 8 bytes per block and BC3 uses 16. Add the levels, then 128 bytes for the header and another 20 for a DX10 extension if present. Even the last tiny mip takes a whole block.

The turrets had their colors back in later game captures with the rotation setup untouched. I changed several materials together, so the red appearance alone doesn't identify a QHDD issue.

### The ribbons looked washed out in the same shot

With emission off, the ribbons already looked gray in daylight. Adding light just made them whiter. In V5.9 I kept the hull region of the `SilkHull` atlas and put the earlier ribbon colors and a separate emission mask in the other region. The normals, occlusion and smaller mips all need the same layout. Padding the islands keeps distant samples from picking up the neighboring color. Only then did I turn emission back on for a night check.

[Back to contents](#top)

<a id="ch04"></a>

## 04 · Two rectangles on the hull. Only one moved.

With the animation paused, a striped rectangle stayed under the railing. The other one only showed up during playback. It looked as if someone was sweeping a square lamp down the side of the ship.

### The 539 vertices under the railing

The patch was called `Bow_patch_MidFrontShape`. The second half of that name points you toward MidFront. The patch actually lives in Bow and sampled a different texture layout from the surrounding hull.

A quick way to check a suspect group is to give it a temporary solid color. If the rectangle changes with it, you've found the right range. In V6.0 I checked the vertex format, remapped the vertical UV coordinate on those 539 vertices and matched both the material reference and identifier to `SilkHull.mfm`. The patch stayed on the ship. That count belongs to this particular export.

### Keeping the pulse inside the painted lines

An emission mask tells me whether a pixel can light up. To move a pulse I also need to know how far that pixel is from the bow. The islands have been turned and flipped to save space. The left side of the atlas might well be the stern.

I rasterized the triangles in UV space, interpolated the ship's longitudinal coordinate across each triangle and extended nearby valid values into the padding. This material stores the resulting phase map in the blue channel of the AO texture. Lines half an atlas apart can light up together if they meet on the hull.

`brightness ≈ line mask × periodic brightness(longitudinal phase − time × speed)`

That's a sketch of the idea. V6.0 used `emissionAnimationMode=1` and dropped the old `animMap` and `animScale`. In V6.1 the main material had `emissivePower=0.32`, `animEmissionPower=12` and `maskSmooth=9`. Check the channel assignments before trying this on another shader.

I also had the pulse running backwards once. Reverse either the phase or the speed, just one. Lock exposure, record a full cycle and follow a single crest past the bow, midships and stern.

[Back to contents](#top)

<a id="ch05"></a>

## 05 · Jagged highlights on the turret sides

Once the red turrets were fixed, I could see a second problem. The side panels still had plenty of detail, yet the two glowing diagonals looked like staircases, especially on the secondaries.

Upscaling the old image enlarged the steps too. In V6.6 I worked on just the color and emission textures for the `AGM069` mains and `AGS011` secondaries. I isolated the side UVs and redrew the edges of the stripes, leaving the mechanical details alone.

If the stripe clips a corner of a pixel, give it a fraction of the brightness. One way to estimate that coverage is to use the signed distance from the pixel center to the edge, approaching 1 inside and 0 outside. I use the same boundary for color and emission, with a slightly narrower glowing core. Otherwise the stripe can look clean in daylight and grow teeth again at night.

I exported these textures at 2048 × 2048, uncompressed with full mip chains. At RGBA8 that's 16 MiB for the top level, about 21.3 MiB with mips, or 85.3 MiB for four textures. Those are unpacked sizes. I didn't measure VRAM use. For a lighter build I'd compare a compressed copy at the same resolution first.

I start close, pull back slowly, then train the turret until I'm looking along the side at a grazing angle. If the stripe breaks up only at a distance, check how much width survives in each mip. If the silhouette itself has a kink, open the mesh in Blender.

[Back to contents](#top)

<a id="ch06"></a>

## 06 · Two ribbons on Bow, only one left on screen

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

### What did 05 actually settle?

Each level used the same shape, 24,214 vertices and 34,000 triangles. I left the bounds and materials alone. I split names and buffer ranges together, so I can't tell you which change alone would have worked. The running lights had a bounds discrepancy of about 0.02652 in both L0 and L1 even in the working baseline.

An orbit can also bring the camera closer to the ship or farther away. I had no live LOD readout or camera track to tell me exactly when a switch occurred. The range to the point of aim won't give you camera distance either.

For a similar fault, move the part from screen center toward the edge and compare the mesh and recorded bounds in the same coordinate space. Compare an unobstructed view against one behind the bridge to test occlusion. If only one face of a thin sheet vanishes, check mirrored winding and backface culling first.

I kept full geometry at long range to make the comparison easier. To save space I'd keep 05 as a reference, decimate only the farthest level, check that its largest local index is below its vertex count and cross the switch distance repeatedly to look for a jump in silhouette.

[Back to contents](#top)

<a id="ch07"></a>

## 07 · The veil swung left. The stars stayed put.

My first stars traveled aft in a straight line. In the one frame where the veil stretched straight out, it looked perfect. Then the fabric swung away and left the stars hanging in midair.

I ended up asking two questions for each star. How far along the veil has it traveled? Where is that part of the veil in this frame?

### One cycle in V5.8

I pinned the roots and assigned vertices a position from 0 at the root to 1 at the tip. Those values survived widening the front and bringing the two strips closer together. I sampled each side separately. Near the roots it's easy to pick up vertices from the other strip.

First, 18 bone tracks move the fabric. Each frame I take the skinned vertices and sample 64 positions along each strip, using a weighted average of nearby vertices to find the center. That gives me two curves that swing with the fabric.

I grouped the stars into 28 tracks alternating between sides. Each cluster interpolates between adjacent samples using its own progress.

`age = ((frame + offset) % period) / period`

Toward the tip I let the clusters spread sideways and shrink out of sight before sending them back to the root. Only the cluster's progress resets. The veil keeps moving.

At 30 fps the two periods are 120 and 180 frames with staggered starts. They line up again at frame 360, giving 361 samples including frame 0. Longer periods slow the drift. Recalculate the common loop length if you change them. Watch all 12 seconds, especially the resets and the loop seam. A still is very good at hiding a one-frame jump.

### Those dots in the fabric are real

I kept the original colors, faded along the length and used ordered 4×4 dithering to turn opacity into a fraction of pixels passing the alpha test. You can see the grid up close and it can shimmer at range. If the veil looks solid white, check where the material samples alpha on the UVs and look at the back face. When zooming out I check that the fabric, clusters and bone motion all survive together.

[Back to contents](#top)

<a id="ch08"></a>

## 08 · Finding Rhode Island's pink radar on another ship

The first pass finally got all the fittings on Rhode Island to match. I switched ships and there was that same pink again. Removing the shared texture fixed the other ship and turned several of Rhode Island's radars gray again.

Now I watch how a radar moves before looking for its files. An antenna, its bracket and the director below can look like one piece and belong to three models. Even the wirework can have a separate material.

`visual → LOD → RenderSet → material identifier → mfm → texture`

I recorded that path for each group. In V6.2 I transformed selected fixed fittings into their hull section's space, grouped the private geometry by original LOD and material, and removed the shared texture overrides. Moving fittings have to stay with their pivot. Bake them into the hull and they'll sit there as the director turns.

In V7.1 I checked both the close and next level of `AD003_Director_Mk51.visual`. In V7.2 I brought four more attachments into Rhode Island's own Mk38 and Mk37 director models. Repainting the housing alone had missed the parts mounted on it.

I compare the original vertex and index data, decode the new ranges group by group, then rotate and zoom in game. For the final check, pick a ship known to share the fitting and compare the same view before installation, with the mod and after removal. Seeing the skin on another player's Rhode Island on my computer is a different issue from coloring another ship class.

### The two yellow and white capstans on the bow

In 20A1 I wanted to hide these two and keep their twins aft. I searched for `AM088` and checked the two symmetric geometry centers. I removed only the render references in Bow's four levels and kept the geometry. There are three names across four levels because the last two share a name. Deduplicating by name would miss a level. I only have an offline check for this change.

[Back to contents](#top)

<a id="ch09"></a>

## 09 · Astern on the telegraph, exhaust still trailing aft

One clip from exhaust test 16 looked particularly bad. White specks spilled down from the aft funnel. I kept coming back to that clip because the lower left corner showed both the engine order and the ship's speed.

| Battle clock | Speed | Aft funnel |
|---|---:|---|
| 29:24 | +41.9 kt | Specks trailed aft |
| 28:59 | +25.1 kt | Astern ordered, still trailing aft |
| 28:34 | −3.5 kt | Specks streamed toward the bow and fell |

In the middle frame the ship was still making 25.1 knots ahead. Reversing the plume the instant I ordered astern would have looked wrong. These frames show the direction at positive and negative speeds. I'd need continuous footage around zero to judge the transition.

### How I got there

The first star cards marked the outlets nicely. Black smoke kept pouring straight through them. Looping the cards made the stars rise, but every time a batch shrank away together it left a gap. Staggering the births filled that gap. Going astern still played the same aft-facing animation.

I'd borrowed propeller event names for the stern in V6.4. In V6.8 and V6.9 I tried Ahead and Astern branches for the funnels. Forcing Astern let me check the animation's direction. It told me nothing about whether the hull section normally received that event. A two-second blend can't start without a transition. When the stock arc in exhaust test 02 finally moved the way I wanted, I kept that call and worked on the appearance.

One B build left me unable to load the ship in port or enter battle. Restoring a working combination got me back in. I never isolated the offending field. If you hit that, roll back first and continue in port or with a replay from the same build.

For another recording I'd frame both outlets, keep the speed indicator visible and go from ahead through a stop to astern and back again. Pick a map without snow if you can. We really did mistake snowflakes for stars later on.

[Back to contents](#top)

<a id="ch10"></a>

## 10 · A hazard sign over the forward funnel

In exhaust test 12A the aft funnel worked and a huge yellow and black sign stood over the forward one. In the 13 series I got a blank outlet, the sign again and, after one restart, two perfectly normal blue plumes. The one I'd changed was supposed to be pink.

I left the aft funnel alone for comparison. Switching the forward one to another built-in preset showed that the sequence could call a particle effect. Copying the preset to a new path left two more questions.

- Did the client read my changes? Give the forward plume a distinctive color and check that it disappears on rollback.
- Remove the global database copy, keep only the ship reference and private files, then restart. Does that color survive?

Neither 12A nor 13 passed the second test. The sign alone couldn't distinguish a missing path, a prototype that failed to parse or an external texture that failed to load. Later, in 17C and 18.2, we saw white specks in blue smoke. Pan away from the ship and the same snow was falling over the water.

### Those names ending in .xml

Of 2,055 sequences I scanned, 482 contained recognizable particle paths. All 1,399 XML references I counted had corresponding prototypes in the stock database. That count covers readable strings only. A standalone `helpers/particles/sfx_fail.xml` also exists in the packages. Its presence doesn't tell us whether the game looks for new files beside it.

I used [this revision of Wows_Paragrams_Unpack](https://github.com/walksQAQ/Wows_Paragrams_Unpack/tree/e16375019d873a47c701b32ff370f475a451706c/uncode_assets). In `fx.py`, `decode_effect_data` reads effects, `encode_region` writes a system region and `encode_metadata_region` writes the metadata region. The two quality levels are high and low, with common metadata in shared.

I'd keep the original structure, unknown bytes and relative offsets, compare an unchanged round trip byte for byte, then edit one value and decode again. The readable XML loses some layout information. In that revision I couldn't find an interface that could losslessly rebuild an entire EffectPrototype from the formatted text and register a new path. I couldn't verify registration by adding an idx or pkg alone either.

[Back to contents](#top)

<a id="ch11"></a>

## 11 · I liked the stars in 15.2. I shipped lilac exhaust.

The first time test 14 worked, the forward funnel was glaring pink and the aft one still had blue arcs. That was exactly the pair of colors I'd been waiting for.

I started with stock blue arcs on both funnels and loaded the experimental database copy. The ship loaded in port. Then I switched only the forward sequence to the edited preset. Two blue arcs told me the client could start. Pink ahead and blue aft showed that the forward outlet had picked up the edit.

### What worked in 15.2

Test 15 put stars on the forward funnel, with black smoke still mixed in from the arc template. I brought the smoke emission curve down to zero, kept the star system and extended it to the aft funnel. Both worked in game in 15.2. Both quality levels used world space, a velocity inheritance factor of 1 and a separate 6×6 star atlas.

Updates were the deal breaker. Even a small delta download left a full database at `res_mods/content/assets.bin` after installation. I'd have to check it again after each game update. Two authors could each change just one ship and still leave the player with two competing versions of the same file.

### One extra plume per outlet

The 16 series tackled particles falling down and only the aft outlet showing up. By 19A I still couldn't reproduce the full 15.2 star plume without the database override. The color was close, but I could barely see it. For the last comparison I changed just one sequence.

| Build | Presets per funnel | Total |
|---|---|---|
| 20B | Forcing | 2 |
| 20A | Forcing plus the regular version | 4, each on a separate node |

Both presets come from the `particles/vehicles/RunSmoke_big_Vulkan_StarTrek` family. Forcing is part of the resource name. In high and low I found a duration field of −1, world-space smoke and velocity inheritance of 1. Those fields don't give me a speed reading.

I kept the denser 20A with a few glints near the outlets and let the native effect carry the plume. Renaming `EP_Smoke_1/2` to suppress black smoke produced missing-anchor messages in the log. Port idle effects and the whistle may also use those points. If you reuse this approach, sound the horn, check damage and idle states, and look at the ship from a distance. Test the smoke screen consumable separately.

[Back to contents](#top)

<a id="ch12"></a>

## 12 · I installed 17C. Parts of 16C were still there.

I wanted a package I could extract straight over the last one. By then the two builds were mixed together and I couldn't give a useful answer to “Which version is installed?” Take a sequence that shipped in 16C and was dropped from 17C. Extract 17C ten times and the old sequence will still be on disk.

After that I started listing the paths found only in the previous build. I install the full package into an empty folder and compare it with an upgraded installation, checking paths and SHA-256 hashes. Shared textures, global databases and loaders deserve a close look. Before removing a leftover, confirm who put it there and match the old hash. I leave files someone else has changed alone.

### Counting files in 20A1-R2

The archive had 479 entries. Subtract the installer and instructions and you get 477 installed files. Of those, 467 lived in Rhode Island's private directory, 9 were dedicated animation resources and one was a shared loader. A path list can catch a stray global override. It can't tell you everything a material references at runtime.

A few details from the installer are worth keeping.

- The player selects the game root. Under bin, the installer picks the highest numbered directory containing the executable, indices and res. A preloaded update can be ahead of the launcher, so I show the target path.
- R2 starts in English with a Chinese option. It preserves an existing `PnFModsLoader.py`. For the other files it skips identical copies and updates changed ones.
- Keeping a backup is opt-in. Temporary rollback still handles failed writes. I tested locked files, damaged archives, undo after edits and repeat installs in temporary folders. I haven't tested a power loss.

### What goes in the public repository?

I keep the notes, the inspection tool and the playable package separate. The first two are here. While review is pending, the installer package, download links and patches capable of reconstructing the package stay private. My submission notes cover the changed exhaust anchors, tested build, unsigned installer and outstanding checks.

Even with my own models I still have to check permissions for outside textures and tools. Before submitting, I check the [WG mod policy](https://www.wargaming.net/support/en/products/wows/article/10720/) and [player content policy](https://legal.wargaming.net/en/user-documents/content-policies/player-content-policy) for the independence notice, third-party assets and AI input terms.

[Back to contents](#top)

<a id="ch13"></a>

## 13 · Spreading out the string of pearls behind the stern

The first visible trail looked like a string of white pearls. I changed the color and got a string of pink pearls. From dead astern I could see the foam spreading to either side while the stars crowded the center.

I drew a widening fan over a top-down screenshot and laid out emission points to match. The stock foam stayed in place. Stars emerge below the stern and the large ribbons and overlap the foam in the camera view. Watch a turn and you'll see the difference. The anchors turn with the ship while the foam already on the water traces a different curve.

### Following star zero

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

### Hiding the emitters inside the ribbons

I sliced `RI_Side` at each target Z in LOD0–3. I mirrored the two sides onto the same half-axis and found the outermost X. For the curved tip I stepped inward 0.045 and took the midpoint between the upper and lower intersections. For the lower edge I stepped in 0.070 and went up 0.034 from the lower intersection of the selected layer. Averaging every hit on a folded section can leave the emitter hovering between two layers.

The script compared the sections across all four levels. These points still belong to the stern skeleton. If I ever animate the large ribbons, I'll have to check whether the emitters peek through.

Reading back 20A3 gave me 40 distinct anchors, each with a matching attach reference. I used `particles/env_seq_fireworks_trail.xml` for 32, adjusting Ch0, 1, 2, 3 and 5. The other eight use `particles/env_crystal_sparks.xml` with only Ch0–2 adjusted. The main lights lean white with pale pink, lavender and ice blue in between. Check the channels again for other presets. A bright dot at range might still look round up close.

### The stop test is still open

I liked the 24-point version underway. The last lower-edge additions only had an offline check. Early build F showed nothing and G stayed lit. In 20A3 the action loops a 3600-second sequence and the only declared trigger is `no_action`. I haven't found a speed signal that enables it only when moving ahead.

For a retest I'd rule out the older Stardrift files, pick a map without snow and run the same replay with and without the stars. Keep the stop, acceleration, turn and reverse in frame. With the foam visible in both runs, watch for new stars after the ship stops.

[Back to contents](#top)

<a id="ch14"></a>

## 14 · The shells went broadside. The turrets snapped forward.

I trained the main battery over the side and fired. The instant the custom flash appeared, the turrets snapped straight ahead and then jumped back on target. The shells kept going exactly where I'd aimed.

I never fixed this. Standard Rhode Island, `PASB720_Rhode_Island`, is back on stock gunfire. If you're about to attach a state machine to a turret, take a look at test J first.

### A turret that snapped even while asleep

I wanted a pink flash, ice-blue arcs and lilac smoke. I suspected the animation was writing the default orientation back to the turret, so I started taking the firing sequence apart.

| Muzzle test | What remained | Firing over the side |
|---|---|---|
| E, F | E removed particles. F replaced playback with sleep too | Both snapped. Neither showed a custom flash |
| G | Idle only, both firing trigger declarations removed | No snap |
| H | Only `shoot` | No snap, no custom flash |
| I | Only `RollBack` | Custom flash and snap |
| J | `RollBack` declared, sleep only, no transitions or particle sequence | Still snapped |
| K | Sequences for both idle and firing | Still snapped |

J reproduced the problem without a custom keyframe writing zero rotation to the turret. In this particular gun setup, keeping the declaration alone was enough. I don't know which part of the client takes over the pose on the firing frame.

Rhode Island's stock `AGM069_14in50_Mk11_Quad.model` has `animationsCount` set to 0. The special AGM170 turret I found has its own RollBack state machine, an animation with Rotate_X and Rotate_Y, and a separate shotEffect. Borrowing the trigger name didn't give the ordinary turret any of those accompanying motions.

### Why there was a propeller on the turret

It made a handy marker. Turn the guns and see what follows. Here's a simplified stock hierarchy. The effect point and recoil node are siblings.

    Scene Root
      Root
        Rotate_Y
          Rotate_X
            HP_gunFireEffect
            Roll_Back1
              HP_gunFire1 … HP_gunFire4

M and N tried the skeleton extender and the visual respectively. Only the bow control appeared. O finally put a propeller above the turret through a looping gun sequence. I turned the turret and the propeller stayed behind. P added an attach track to `Root|Rotate_Y` and the marker followed the traverse.

In Q I attached continuous smoke to `Root|HP_gunFireEffect`. It followed traverse too. Stock gunfire followed elevation, but I didn't establish how accurately the custom smoke tracked elevation. Continuous smoke also gets to skip the hard part of a muzzle flash. It never has to wait for a shot.

R and S put an independent state machine on a child model in the sequence. Only the outer marker showed up. In T the gun used the same state machine directly and the inner marker appeared. Seeing the child model tells me very little about whether its animation runs or whether it receives a firing event.

### Florida uses AGM069 too

I looked up `HP_AGM_1` through `HP_AGM_3` under `A_Artillery`. All three ships had `miscFilterMode` set to false. The numbers below count entries in `miscFilter`.

| Ship | No. 1 | No. 2 | No. 3 |
|---|---:|---:|---:|
| Rhode Island | 0 | 0 | 0 |
| Black Rhode Island | 0 | 0 | 0 |
| Florida | 2 | 11 | 8 |

All three standard Rhode Island mounts also had empty `customMiscs`. Some special skins name turret attachments in `nodesConfig` through `customMiscs.battle`, with `shoot` declared in the attachment's own state machine. That's why I suspect attachment filtering. I have no runtime trace showing what the controller rejected.

### The last attempt used animatedMiscs.xml

The stock table had 19 entries. I found a delayed effect on a port idle action and a battleStart example for `WM222_Dancer`. I couldn't find a shoot example to follow.

V tried an idle action on a numbered propeller instance. W1 used two unnumbered types and registered only one. Both appeared over the bow, neither over the turrets. With the ship stopped I saw no rotation or smoke. X changed only the action type from idle to battleStart. Nothing visible happened at battle start. The stock WM222 uses battleStart for both the action and the trigger. My propeller requested forward. X can't tell us whether the client ignored the XML. I prepared a stock control for Y but never tested it in game.

Special skins also have a `peculiarityEffects` mapping. I could read back an edited parameter copy offline. I stopped there because this approach needed a full GameParams override.

If you find a stock attachment that receives individual firing events on one ship, I'd love to see the build number and field paths in an issue. The most useful clip would show a single turret firing broadside, then a salvo, at two elevations. Keep the mount, barrels, flash and shell trajectory in frame. Finally check Florida for any changes to the shared turret.

On cleanup I restored two skeleton extenders and removed seven extra files, including XML, sequences, state machines and a test model. Copying the old build over the experiment would have left all seven behind.

[Back to contents](#top)

## Comparing builds

I use [check_zip.py](../check_zip.py) to see exactly what changed. Run it from the repository root with Python 3.9 or later.

```bash
python check_zip.py before.zip after.zip
python check_zip.py after.zip --manifest
```

Check `added`, `removed` and `changed` first. The comparison picks up case-only changes too. The second command lists SHA-256 hashes. The script reads all decompressed data without executing the contents, so check the expanded size first. The `review` list flags scripts and global paths for a closer look.

## Got a different result?

Copy the [test sheet](TESTS.md) into an issue. Include your build, graphics settings, changed files and a camera angle that reproduces the problem. Redact personal details and leave out full logs, stock databases and assets you don't have permission to share.

This repository contains notes and an inspection tool only. There's no playable mod here. No open license has been specified. Please contact the author before republishing. This independent player project is unaffiliated with Wargaming and has no endorsement or support from Wargaming. All trademarks and game copyrights belong to their respective owners.
