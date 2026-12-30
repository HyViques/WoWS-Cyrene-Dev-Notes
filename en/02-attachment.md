# 02 · Rhode Island resource names and attachment coordinates

[简体中文](../02-attachment.md) · [Contents](README.md)

The project registers the ship through the [Content SDK](https://github.com/wgmods/Mods-API-Documentation/blob/main/docs/PythonAPI/contentSDK.md) with `contentSdk.registerShipMod('ASB720_Rhode_Island')`. Hull models retain the resource name `ASB301_Rhode_Island_1952`. The identifiers serve different purposes. Replacing the prefix throughout the project would break existing references. Successful ship registration does not establish whether custom particles have been registered.

The table lists attachments by hull section. For the mast veil, the starting point is the skeleton and animation tracks in MidBack.

| Section | Decorations | Checks |
|---|---|---|
| Bow | Wings and two forward ribbon pairs | Centerline, mirrored winding, distant LODs |
| MidFront | Long amidships ribbons and visible halo | Hidden back faces exported twice |
| MidBack | Mast veil and stars | Skin weights, bone names, tracks |
| Stern | Aft ribbons and wake | Which way is aft, where the anchors sit |

## Reparenting and coordinate conversion

Save the object's world matrix in Blender before reparenting and restore its world transform afterward. For static meshes, align axes and units before converting vertices into the target section's local space.

`section vertex = inverse(section world matrix) × object world matrix × local vertex`

Applying the parent transform again after baking this conversion offsets the mesh. Skinned meshes also require a check of the bind pose and bone weights.

For jagged ribbon highlights, inspect non-manifold edges and holes on a copy. Compare the sign of the transform determinant, face winding, normals and UVs before and after mirroring. Preview smooth shading and one level of subdivision, preserving intentional openings in the veil and wings. Compare vertex counts, silhouettes and UV seams before applying modifiers.

## Exported references

Locate the RenderSet for the affected LOD in the `.visual`. Check its node, vertex and index ranges in the `.geometry`, the `.mfm` and texture references. For moving attachments, inspect the state machine and sequence, then verify tracking as the turret traverses.

---

[Previous](01-design.md) · [Contents](README.md) · [Next](03-dds.md)
