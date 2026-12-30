# 02 · Why Rhode Island has two IDs in the same mod

[简体中文](../02-attachment.md) · [Contents](README.md)

The registration call reads `contentSdk.registerShipMod('ASB720_Rhode_Island')`. Open the hull folder and you'll find `ASB301_Rhode_Island_1952` everywhere. I kept both. The [Content SDK](https://github.com/wgmods/Mods-API-Documentation/blob/main/docs/PythonAPI/contentSDK.md) uses the first to identify the ship. The second belongs to the hull resources. A global rename would break working references. Registering the ship tells me nothing about whether a new particle effect will load.

Here's the lookup table I use. If the veil goes missing, I can open MidBack without searching the whole ship for “Ribbon”.

| Section | Decorations | What I check |
|---|---|---|
| Bow | Wings and two forward ribbon pairs | Centerline, mirrored winding, distant LODs |
| MidFront | Long amidships ribbons and visible halo | Hidden back faces exported twice |
| MidBack | Mast veil and stars | Skin weights, bone names, tracks |
| Stern | Aft ribbons and wake | Which way is aft, where the anchors sit |

## Keeping the object in place

In Blender I save the object's world matrix, change its parent, then restore the matrix. For a static mesh I convert vertices into the ship section's space after matching axes and units.

`section vertex = inverse(section world matrix) × object world matrix × local vertex`

Once that's baked into the vertices, applying the parent transform again moves the mesh twice. The rigged veil also needs a check of its bind pose and weights.

The highlights on the side ribbons used to look serrated. On a copy I checked non-manifold edges and holes, compared determinant signs, winding, normals and UVs across the mirror, then tried smooth shading and one subdivision level. Some openings in the veil and wings belong there. I compare the outline, vertex count and seams before applying modifiers.

If a part goes missing in game, I start with its RenderSet at the affected LOD in the `.visual`. I follow the node to the vertex and index ranges in the `.geometry`, then check the `.mfm` and textures. For moving parts I also look up the state machine and sequence. Swinging a turret around is a quick way to see what an attachment is really following.

---

[Previous](01-design.md) · [Contents](README.md) · [Next](03-dds.md)
