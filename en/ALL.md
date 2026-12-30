<a id="top"></a>

# Rhode Island Cyrene skin development research notes

[简体中文](../ALL.md) · [Individual chapters](README.md) · [Test records](TESTS.md)

These notes cover resource structure, texture processing, model attachments, particle effects and in-game tests for the Rhode Island Cyrene skin. Each chapter distinguishes observed behavior from proposed explanations and outstanding tests.

Topics include [LOD comparisons in chapter 06](06-lod.md), [wake emitters and animation in chapter 13](13-wake.md) and [turret orientation during firing in chapter 14](14-muzzle.md).

The tests used World of Warships WG Windows build `13699633`. Test identifiers are local to each chapter. Include the chapter when citing a test. Resource names, structures and attachment points may vary by build.

## Contents

- [01 · UV continuity across turret surfaces](#ch01)
- [02 · Rhode Island resource names and attachment coordinates](#ch02)
- [03 · DDS texture fragments and material errors](#ch03)
- [04 · Hull texture patches and longitudinal light animation](#ch04)
- [05 · Antialiasing emissive stripes on turret sides](#ch05)
- [06 · Ribbon visibility across hull LODs](#ch06)
- [07 · Tracking stars on a skeletal mesh veil](#ch07)
- [08 · Ship-specific materials and shared fittings](#ch08)
- [09 · Exhaust direction and actual ship speed](#ch09)
- [10 · Particle prototype registration and external overrides](#ch10)
- [11 · Exhaust presets and database override risks](#ch11)
- [12 · Mod update cleanup and installer verification](#ch12)
- [13 · Stern wake emitter placement and animation tests](#ch13)
- [14 · Turret orientation during broadside fire](#ch14)

<a id="ch01"></a>

## 01 · UV continuity across turret surfaces

The initial texture appeared continuous from above. At deck height, the roof edge obscured the pattern and left a large area of plain dark purple on the turret side. Training the guns outboard also separated the turret stripes from the matching lines on the deck.

### Matching the roof and side panels

Short angled stripes now terminate on the main turret itself, so the design remains complete at any bearing. Mark each intersection with the roof edge, locate the corresponding point on the side UV island, then compare stripe width and direction across the edge on the model. The smaller secondary turrets retain only one or two main stripes.

### Checking port and starboard UVs

Overlay the UV wireframe exported from Blender on the original texture. Number the islands under review and mark the direction of the bow. Compare the numbers and arrows on both sides of the model. Reversed numbers indicate possible mirroring. Repeated numbers call for an overlap check. If both sides sample the same pixels, separate the UVs before adding different lettering.

At full-ship scale, railings and fittings already occupy much of the space around the bridge and funnels. Broad pearl-white areas there help distinguish the pink and lavender feathers extending aft from the forward turrets. Narrow highlights trace structural edges, with stars concentrated at bends in the stripes.

Check the two directions separately. The feather tips point toward the bow, while the peak of the animated glow travels aft.

[Back to contents](#top)

<a id="ch02"></a>

## 02 · Rhode Island resource names and attachment coordinates

The project registers the ship through the [Content SDK](https://github.com/wgmods/Mods-API-Documentation/blob/main/docs/PythonAPI/contentSDK.md) with `contentSdk.registerShipMod('ASB720_Rhode_Island')`. Hull models retain the resource name `ASB301_Rhode_Island_1952`. The identifiers serve different purposes. Replacing the prefix throughout the project would break existing references. Successful ship registration does not establish whether custom particles have been registered.

The table lists attachments by hull section. For the mast veil, the starting point is the skeleton and animation tracks in MidBack.

| Section | Decorations | Checks |
|---|---|---|
| Bow | Wings and two forward ribbon pairs | Centerline, mirrored winding, distant LODs |
| MidFront | Long amidships ribbons and visible halo | Hidden back faces exported twice |
| MidBack | Mast veil and stars | Skin weights, bone names, tracks |
| Stern | Aft ribbons and wake | Which way is aft, where the anchors sit |

### Reparenting and coordinate conversion

Save the object's world matrix in Blender before reparenting and restore its world transform afterward. For static meshes, align axes and units before converting vertices into the target section's local space.

`section vertex = inverse(section world matrix) × object world matrix × local vertex`

Applying the parent transform again after baking this conversion offsets the mesh. Skinned meshes also require a check of the bind pose and bone weights.

For jagged ribbon highlights, inspect non-manifold edges and holes on a copy. Compare the sign of the transform determinant, face winding, normals and UVs before and after mirroring. Preview smooth shading and one level of subdivision, preserving intentional openings in the veil and wings. Compare vertex counts, silhouettes and UV seams before applying modifiers.

### Exported references

Locate the RenderSet for the affected LOD in the `.visual`. Check its node, vertex and index ranges in the `.geometry`, the `.mfm` and texture references. For moving attachments, inspect the state machine and sequence, then verify tracking as the turret traverses.

[Back to contents](#top)

<a id="ch03"></a>

## 03 · DDS texture fragments and material errors

The main turrets and stern aircraft catapults both rendered red. Their shared ability to rotate initially drew attention to the rotation settings. The investigation then checked whether the DDS files referenced by the materials could decode at every resolution after relocation to the ship-specific directory.

The V5.9 script found the `QHDD` marker at byte offsets 36–39 (counting from 0) in several DDS files. Some samples stored high-resolution mip levels in separate files with the same base name. Copying the main file alone can omit those levels. Clearing the marker cannot restore missing image data.

### Reassembly and size checks

Follow the material references to the main DDS and its fragments. Check the pixel format and DX10 extension header. Assemble matching mip levels in descending resolution, update the width, height and mip count, then decode the resulting file again.

For these block-compressed textures, BC1 uses 8 bytes per block and BC3 uses 16. Each level occupies at least one block.

`bytes per level = max(1, ceil(w/4)) × max(1, ceil(h/4)) × bytes per block`

Add the 128-byte standard header to the sum of the level sizes, plus 20 bytes if the DX10 extension is present.

The turret colors returned to normal in subsequent game tests with the original rotation settings intact. Several materials changed together without individual rollback tests, so the results cannot attribute every red material to missing QHDD fragments.

### Gray base color on the side ribbons

The ribbons still appeared gray in daylight with emission disabled. V5.9 retained the hull region of the `SilkHull` atlas and restored the earlier ribbon colors in a separate region with an independent emission mask. Normals, occlusion and all mip levels follow the same layout. Extending edge pixels beyond the UV islands reduces color bleeding at distance. After correcting the base color, restore emission and check the night view.

[Back to contents](#top)

<a id="ch04"></a>

## 04 · Hull texture patches and longitudinal light animation

A vertical striped patch remained below the railing with the animation disabled. A separate rectangular highlight moved along the hull only during playback. The investigation examined the patch UVs and the emission mask separately.

### Locating the stationary stripes

Despite the MidFront suffix, `Bow_patch_MidFrontShape` belongs to Bow. Its texture layout differed from the adjacent hull surface. Temporarily assigning a solid color to the candidate group allows its coverage to be checked against the striped area.

After checking the vertex format, V6.0 remapped the vertical UV coordinate on the group's 539 vertices and aligned both the material reference and identifier with `SilkHull.mfm`. The patch geometry remained intact. The vertex count applies to this export only.

### Phase and emission coverage

The emission mask defines where light can appear. The phase map records each pixel's longitudinal position on the hull. Rotated and flipped UV islands prevent the texture's horizontal coordinate from representing this position directly.

Rasterize the mesh triangles in UV space, interpolate the longitudinal coordinate inside each triangle and extend nearby valid values into the padding. This material stores phase in the AO texture's blue channel. Stripe segments at the same longitudinal position can then reach peak brightness together even when separated in the atlas.

`brightness ≈ line mask × periodic brightness(longitudinal phase − time × speed)`

This expression illustrates the relationship. V6.0 used `emissionAnimationMode=1` and removed `animMap` and `animScale`. The V6.1 main material used `emissivePower=0.32`, `animEmissionPower=12` and `maskSmooth=9`. Other shaders may assign channels differently.

To reverse travel, change either the phase direction or the sign of the speed. Record a full cycle with exposure locked and compare the arrival times of the same peak at the bow, midships and stern.

[Back to contents](#top)

<a id="ch05"></a>

## 05 · Antialiasing emissive stripes on turret sides

After the main turret colors were restored, two diagonal highlights still showed visible steps at close range, particularly on the secondary turrets. Surrounding panel details remained clear. Enlarging the existing texture preserved the steps.

V6.6 changed only the color and emission textures of the `AGM069` main guns and `AGS011` secondaries. The stripe boundaries were recalculated within the side-panel UVs while preserving mechanical details.

For pixels partially covered by a stripe, the signed distance from the pixel center to the boundary can approximate coverage. Coverage approaches 1 inside and 0 outside. Color and emission share the same outline, with a slightly narrower emissive core to reduce aliasing along bright edges.

The textures were exported at 2048 × 2048 without compression and with complete mip chains. At RGBA8 the top level occupies 16 MiB, a full chain about 21.3 MiB and four textures about 85.3 MiB. These are unpacked data sizes. Actual VRAM use was not measured. For a compression comparison, hold resolution constant and compare edge quality.

Inspect the stripes up close, zoom out gradually, then rotate the turret to a grazing angle. Breaks visible only at a distance warrant checking stripe width and coverage at each mip level. Angular changes in the silhouette itself warrant a mesh inspection in Blender.

[Back to contents](#top)

<a id="ch06"></a>

## 06 · Ribbon visibility across hull LODs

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

### Findings and limits

Each level in 05 used 24,214 vertices and 34,000 triangles. Bounds and materials remained unchanged. Group names and buffer ranges changed together, so their individual necessity remains unknown. The running lights already showed a bounds discrepancy of about 0.02652 in both L0 and L1 in the working baseline.

An orbit may change camera distance as well as viewing angle. The replay lacked live LOD data and a camera track, so the exact switching frame remains unknown. Aiming range cannot substitute for camera distance.

To investigate further, move the object from screen center toward the edge and compare mesh extents and recorded bounds in the same space. Compare open water with a view obstructed by the bridge to assess occlusion. If only one side of a thin sheet disappears, check mirrored winding and backface culling first.

The distant levels retained full geometry for comparison. A follow-up test could keep 05 as a baseline, simplify only the farthest level, verify that the maximum local index is below the group vertex count and inspect the silhouette across repeated LOD changes.

[Back to contents](#top)

<a id="ch07"></a>

## 07 · Tracking stars on a skeletal mesh veil

The initial stars traveled aft on straight paths. They aligned with the stretched veil but separated from its surface as the fabric swung sideways.

### Trajectory sampling in V5.8

Calculate progress along the veil separately from its surface position in the current frame. Pin both roots and assign each vertex a longitudinal parameter from 0 at the root to 1 at the tip. Preserve this parameter when adjusting the front width or opening angle. Sample the two strips separately to avoid picking up vertices from the opposite side near the roots.

The mesh uses 18 bone tracks. Each frame, sample the skinned vertices at 64 positions per side. Weighted averages of nearby vertices give two centerlines that deform with the fabric.

The stars form 28 clusters with tracks alternating between sides. Each cluster interpolates between adjacent samples using its normalized progress.

`age = ((frame + offset) % period) / period`

Toward the tip, increase lateral spread and reduce cluster scale. Reset progress to the root only after the cluster disappears. The veil animation continues uninterrupted.

At 30 fps the staggered clusters use periods of 120 and 180 frames. Both repeat at frame 360, giving 361 samples including frame 0. Longer periods reduce drift speed and require recalculating the common cycle. Record a full 12 seconds for this version and inspect cluster resets and the loop seam.

### Opacity and distant views

The final material retains the original colors and fades along the veil. Ordered 4×4 dithering converts opacity into the fraction of pixels passing the alpha test. The grid is visible up close and may shimmer at a distance. For a solid white veil, check the sampled alpha and UV region, then inspect back faces. Verify the fabric, clusters and skeletal animation together across LOD changes.

[Back to contents](#top)

<a id="ch08"></a>

## 08 · Ship-specific materials and shared fittings

An early shared texture override applied Rhode Island's colors to other ships using the same radar fittings. Removing the override restored the original colors on some of Rhode Island's radars as well.

Separate static structures from rotating components before tracing the radar. The antenna, bracket and director may belong to different models. Wirework and solid surfaces can also use different materials. Trace each group through the following references.

`visual → LOD → RenderSet → material identifier → mfm → texture`

V6.2 transformed selected fixed fittings into the relevant hull section's coordinate system, organized ship-specific geometry by original LOD and material, and removed shared texture overrides. Rotating fittings retained their motion hierarchy. Baking them into the static hull would prevent them from following the pivot.

V7.1 checked material bindings at the nearest two levels of `AD003_Director_Mk51.visual`. V7.2 added four attachments to Rhode Island's own Mk38 and Mk37 director models, covering parts missed by the earlier housing-only change.

Compare vertex and index data for the original groups, decode each new range and check rotation and LOD changes in game. Use identical views of another ship known to share the fitting before installation, after installation and after removal. A ship-specific skin may still appear locally on other players' Rhode Islands.

### Hiding the bow capstans

20A1 hid the two yellow and white bow capstans while retaining the matching stern fittings. The search used `AM088` and the symmetric geometry centers to identify the groups. Only the corresponding render references were removed across Bow's four levels. The underlying geometry remains. The last two levels share a name, giving three names across four levels. Check each level individually. This change received offline verification only.

[Back to contents](#top)

<a id="ch09"></a>

## 09 · Exhaust direction and actual ship speed

In exhaust test 16, white particles from the aft funnel drifted downward. The replay displayed the engine telegraph and actual speed together in the lower left corner, allowing comparison of particle direction before and after the astern order.

| Battle clock | Speed | Aft funnel |
|---|---:|---|
| 29:24 | +41.9 kt | Specks trailed aft |
| 28:59 | +25.1 kt | Astern ordered, still trailing aft |
| 28:34 | −3.5 kt | Specks streamed toward the bow and fell |

At 28:59 the ship was still moving ahead at 25.1 kt after the astern order. Particles continued to trail aft. By 28:34 speed had reached −3.5 kt and the particles moved toward the bow. Direction matched the sign of actual speed at all three samples. These observations establish neither the smoothness of the transition through zero nor a direct speed input to the effect.

### Animation and event delivery

Static star cards marked the outlets while the stock black smoke continued to emit. In the looping version, entire batches shrank and reset together, interrupting the plume. Staggered emission reduced the gaps but the animation kept its original direction when reversing.

The V6.4 stern experiment reused propeller event names. V6.8 and V6.9 added Ahead and Astern branches for exhaust. Forcing Astern checked animation direction without confirming event delivery to the hull section during normal play. Without an event, the configured two-second blend cannot start. The stock arc in exhaust test 02 moved in the intended direction, so subsequent appearance tests retained that call.

Exhaust build B prevented the ship from loading in port and blocked battle entry. Restoring a working combination resolved the issue without isolating a single field. In similar cases, roll back first and continue testing in port and with a replay from the same build.

For a repeat test, keep both outlets and the speed indicator in a fixed view through forward motion, a stop, reverse and forward motion again. A snow-free map helps distinguish background particles from stars emitted at the funnels.

[Back to contents](#top)

<a id="ch10"></a>

## 10 · Particle prototype registration and external overrides

In exhaust test 12A the forward funnel showed a yellow and black warning graphic while the aft funnel worked normally. In the 13 series the forward outlet showed no effect, the warning graphic or the original blue effect after a restart. The intended pink effect did not appear consistently. The graphic alone cannot distinguish a path lookup failure, prototype parsing error or missing external texture.

### Paired funnel test

The aft funnel retained its original configuration. Only the forward sequence changed. The procedure separated three checks.

1. Switch the forward outlet to another existing stock preset to check particle playback from the sequence.
2. Assign the test preset a distinctive color and check the forward outlet before and after rollback.
3. Remove the global database copy, retain only the ship-specific reference and independent files, then restart and check the color again.

Neither 12A nor 13 passed the third check. In 17C and 18.2, white specks near the plume were also visible in the background away from the ship. They were scene snow and provided no evidence of star emission.

### XML paths and binary prototypes

Of 2,055 sequences scanned, 482 contained recognizable particle paths. All 1,399 recorded XML path references matched prototypes in the stock database. The scan covered identifiable plain-text references only. A standalone `helpers/particles/sfx_fail.xml` also exists in the packages. Its presence does not establish automatic registration of new files in that directory.

In the [tested revision of Wows_Paragrams_Unpack](https://github.com/walksQAQ/Wows_Paragrams_Unpack/tree/e16375019d873a47c701b32ff370f475a451706c/uncode_assets), `fx.py` uses `decode_effect_data` to read effects, `encode_region` to write system regions and `encode_metadata_region` to write metadata regions. The high and low regions contain quality-specific data, with shared metadata in shared.

Preserve the original structure, unknown bytes and relative offsets. Compare an unchanged round trip byte for byte before editing a single value and decoding again. Formatted XML omits some layout information. The review found no interface for rebuilding an entire EffectPrototype losslessly from formatted text and registering a new path. Registration by adding an idx or pkg alone remains unverified.

[Back to contents](#top)

<a id="ch11"></a>

## 11 · Exhaust presets and database override risks

Exhaust test 14 first loaded the experimental database copy with stock blue arcs on both funnels and confirmed that the ship loaded in port. Only the forward sequence was then switched to the edited preset. The forward effect turned pink while the aft one stayed blue, confirming that the forward outlet used the edited effect.

### Dual-funnel stars in 15.2

In test 15 the forward stars still contained black smoke from the arc template. Setting the smoke emission curve to zero retained the star system. The same change was then applied aft. Both outlets passed the 15.2 in-game test. Both quality levels used world space and a velocity inheritance factor of 1. The stars used a separate 6×6 atlas.

Maintenance costs ruled out this approach for distribution. Even a delta download required a full database copy at `res_mods/content/assets.bin` after installation, with renewed checks after each game update. If two mods override that path, installing one over the other leaves only one database, even when they modify different ships.

### Exhaust without a database override

The 16 series addressed falling particles and the missing forward plume. By 19A the full 15.2 star plume still could not be reproduced without a database override. The color was close to the target but the plume was too transparent. Builds 20A and 20B differed only in one sequence to compare density.

| Build | Presets per funnel | Total |
|---|---|---|
| 20B | Forcing | 2 |
| 20A | Forcing plus the regular version | 4, each on a separate node |

Both used the `particles/vehicles/RunSmoke_big_Vulkan_StarTrek` family. Forcing is part of the resource name. Both the regular and Forcing presets had a duration field of −1 in high and low, world-space smoke and velocity inheritance of 1. These fields do not provide a speed reading.

The denser 20A retained a few stars near the outlets and used native plume motion. Renaming `EP_Smoke_1/2` to suppress black smoke produced missing-anchor log entries. Port idle and whistle effects may share these nodes. Further checks should cover the whistle, damage, idle and distant views. Test the smoke screen consumable separately.

[Back to contents](#top)

<a id="ch12"></a>

## 12 · Mod update cleanup and installer verification

Installing 17C over 16C left files from the earlier build. A sequence included in 16C and omitted from 17C remains on disk regardless of how many times 17C is extracted.

An update manifest should list added, modified and removed paths. Install the complete package in an empty directory and compare it with an upgraded installation by path and SHA-256. Check shared textures, global databases and loaders in particular. Remove only files of confirmed origin that match the previous build's hashes. Preserve unrelated files and user modifications.

### 20A1-R2 inventory

The archive contained 479 entries. Excluding the installer and instructions left 477 installed files, comprising 467 in Rhode Island's private directory, 9 dedicated animation resources and one shared loader. A path inventory identifies global overrides. Shared material dependencies still require inspection of runtime references.

### Installation and rollback

After the player selects the game root, the installer chooses the highest numbered directory under bin containing the executable, indices and res. A preloaded build may be newer than the one in use, so the installer displays the target path for verification.

R2 defaults to English and offers Chinese. It preserves an existing `PnFModsLoader.py`. For other files, it skips identical copies and updates changed content.

Persistent backups are opt-in. Temporary rollback remains available for failed writes. Temporary-directory tests covered locked files, damaged archives, undo after edits and repeated installation. Recovery after a power loss remains untested.

### Public documentation and review materials

Development notes, inspection tools and installable packages are managed separately. Only the first two are public here. Packages, download links and patches capable of reconstructing the package remain private during review. Submission notes should identify changes to exhaust anchors, the tested build, the unsigned installer and outstanding checks.

Check permissions separately for models, external textures and tools. Before submission, consult the [WG mod policy](https://www.wargaming.net/support/en/products/wows/article/10720/) and [player content policy](https://legal.wargaming.net/en/user-documents/content-policies/player-content-policy) regarding independence notices, third-party assets and AI input terms.

[Back to contents](#top)

<a id="ch13"></a>

## 13 · Stern wake emitter placement and animation tests

The initial wake concentrated particles along the stern centerline. Changing their color left the trail substantially narrower than the spreading white foam.

A top-down screenshot provided the outline for a fan of emitters widening aft. The stock foam remains visible beneath stars emitted from the stern and outer ribbons. The two effects overlap visually. During a turn, the anchors follow the ship while existing foam remains along the earlier track, so their paths may diverge.

### Anchor and sequence references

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

### Placement inside the ribbons

Slice the `RI_Side` mesh at selected Z values in LOD0–3. Mirror both sides onto the same half-axis and locate the outermost X. For the curved tip, move inward 0.045 and use the midpoint between the upper and lower intersections. For the lower edge, move inward 0.070 and upward 0.034 from the lower intersection of the selected layer. On folded sections, averaging all intersections can place an anchor between layers.

The script compared cross sections across all four levels. The anchors remain on the stern skeleton. Any future ribbon deformation requires a new check that the edges still conceal the emitters.

### File inspection and in-game tests

In 20A3, 40 distinct anchors matched 40 attach references. Of these, 32 use `particles/env_seq_fireworks_trail.xml` with adjustments to Ch0, 1, 2, 3 and 5. The other 8 use `particles/env_crystal_sparks.xml` with adjustments to Ch0–2. The palette combines predominantly white lights with pale pink, lavender and ice blue. When changing presets, check channel assignments and inspect particle shape at close range.

The 24-point stern layout was tested underway. The final lower-edge additions received offline checks only. Early build F showed no visible effect and G remained active continuously. The 20A3 action loops a 3600-second sequence. The only declared trigger is `no_action`. A speed signal that enables emission only during forward travel remains unconfirmed.

For a repeat test, exclude older Stardrift files and compare the same snow-free replay with the star layer enabled and disabled. Record stops, forward motion, turns and reverse. Check that white foam remains and distinguish new emission after stopping from particles still fading out.

[Back to contents](#top)

<a id="ch14"></a>

## 14 · Turret orientation during broadside fire

When firing over the side, the turret model briefly returned to its default bearing as the custom flash appeared, then resumed the aimed bearing. Shells continued along the original line of aim.

The issue remains unresolved. Standard Rhode Island, `PASB720_Rhode_Island`, has reverted to the stock gunfire configuration.

### Firing trigger comparison

The initial effect combined a pink flash, ice-blue arcs and lilac smoke. The first hypothesis was that the firing animation restored the default turret orientation. Successive tests removed particles, actions and state transitions while observing broadside fire.

| Muzzle test | State machine configuration | Broadside test |
|---|---|---|
| E, F | E removed particles. F also replaced playback with sleep | Both snapped without a custom flash |
| G | Idle only, both firing trigger declarations removed | No snap |
| H | Only `shoot` | No snap, no custom flash |
| I | Only `RollBack` | Custom flash and snap |
| J | `RollBack` declared, sleep only, no transitions or particle sequence | Still snapped |
| K | Sequences for both idle and firing | Still snapped |

Test J reproduced the snap without custom rotation keyframes. In this gun configuration, retaining the `RollBack` declaration alone was sufficient to reproduce the fault. How the client handles turret orientation at the instant of firing remains unknown.

Rhode Island's stock `AGM069_14in50_Mk11_Quad.model` has an `animationsCount` of 0. The special AGM170 turret has a dedicated RollBack state machine, animation involving Rotate_X and Rotate_Y, and a separate shotEffect configuration. The different resources and trigger conditions limit what can be inferred from a matching trigger name.

### Attachment tracking and firing events

A propeller model served as a position marker during turret traverse. In the simplified stock hierarchy below, the muzzle effect point and recoil node are siblings.

    Scene Root
      Root
        Rotate_Y
          Rotate_X
            HP_gunFireEffect
            Roll_Back1
              HP_gunFire1 … HP_gunFire4

M and N placed anchors in the skeleton extender and visual respectively. Only the bow control appeared. In O a looping gun sequence displayed the marker above the turret, but it stayed in place during traverse. In P an attach track targeting `Root|Rotate_Y` made the marker follow traverse.

In Q continuous smoke attached to `Root|HP_gunFireEffect` also followed traverse. Stock gunfire tracked elevation in game. The elevation accuracy of the custom smoke has not been verified separately. Continuous playback cannot establish delivery of individual firing events.

R and S assigned an independent state machine to a child model in the sequence. Only the outer marker appeared. In T the internal marker appeared when the same state machine was assigned directly to the gun. Child model visibility alone cannot establish whether its state machine ran or received a firing event.

### Attachment settings on ships sharing AGM069

The comparison covered `HP_AGM_1` through `HP_AGM_3` under `A_Artillery` on three ships. All mounts had `miscFilterMode` set to false. The table counts `miscFilter` entries. Runtime attachment counts were not measured.

| Ship | No. 1 | No. 2 | No. 3 |
|---|---:|---:|---:|
| Rhode Island | 0 | 0 | 0 |
| Black Rhode Island | 0 | 0 | 0 |
| Florida | 2 | 11 | 8 |

All three standard Rhode Island mounts had empty `customMiscs`. Some special skins specify turret attachments through `customMiscs.battle` in `nodesConfig`. The attachments' own state machines declare `shoot`. These configurations suggest a possible filtering mechanism. Without runtime controller records, the effect of an empty list remains unconfirmed.

### animatedMiscs.xml and stock mappings

The 19 stock entries included a delayed effect on a port idle action and a battleStart example for `WM222_Dancer`. No directly comparable shoot configuration was found.

V tested an idle action on a numbered propeller instance. W1 used two unnumbered propeller types and registered one. Both markers appeared over the bow and neither appeared on the turrets. No rotation or smoke was visible while stationary. X changed only the action type from idle to battleStart. No visible response occurred at battle start. Stock WM222 uses battleStart for both the action and trigger, whereas the experiment requested forward. X therefore cannot determine whether the client read the XML. A stock control was prepared for Y but never tested in game.

Special skins also use a `peculiarityEffects` mapping. The edited parameter copy could be read back offline. The approach required a full GameParams override, so no in-game trial followed.

### Further testing and rollback

A useful reference would be a native attachment that receives individual firing events. Please include the build and field paths with any example. Test a single turret broadside followed by a salvo, using near and distant targets to vary elevation. Record the mount, barrels, flash position and trajectory together. Then check Florida for effects on the shared AGM069 turret.

Rollback restored two skeleton extenders and removed seven additional files, including XML, sequences, state machines and a test model. Reinstalling the previous version alone would leave those files in place.

[Back to contents](#top)

## Package comparison

Run [check_zip.py](../check_zip.py) from the repository root with Python 3.9 or later. The first command compares two packages. The second lists SHA-256 hashes for individual files.

```bash
python check_zip.py before.zip after.zip
python check_zip.py after.zip --manifest
```

The script lists additions, removals and changes under `added`, `removed` and `changed`. It records case-only path changes and reads decompressed data without executing the contents. Check the expanded size before running and inspect scripts and global paths flagged under `review`.

## Reporting results

Use the [test sheet](TESTS.md) to report results from other builds. Include the build number, graphics settings, modified files and camera view. Remove personal information and omit full logs, stock databases and assets without redistribution permission.

This repository contains documentation and an inspection tool only. No installable mod is distributed here. No open license has been specified. Please contact the author before republishing. This independent player project is unaffiliated with Wargaming and has no endorsement or support from Wargaming. Trademarks and game copyrights belong to their respective owners.
