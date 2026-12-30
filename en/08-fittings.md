# 08 · Finding Rhode Island's pink radar on another ship

[简体中文](../08-fittings.md) · [Contents](README.md)

The first pass finally got all the fittings on Rhode Island to match. I switched ships and there was that same pink again. Removing the shared texture fixed the other ship and turned several of Rhode Island's radars gray again.

Now I watch how a radar moves before looking for its files. An antenna, its bracket and the director below can look like one piece and belong to three models. Even the wirework can have a separate material.

`visual → LOD → RenderSet → material identifier → mfm → texture`

I recorded that path for each group. In V6.2 I transformed selected fixed fittings into their hull section's space, grouped the private geometry by original LOD and material, and removed the shared texture overrides. Moving fittings have to stay with their pivot. Bake them into the hull and they'll sit there as the director turns.

In V7.1 I checked both the close and next level of `AD003_Director_Mk51.visual`. In V7.2 I brought four more attachments into Rhode Island's own Mk38 and Mk37 director models. Repainting the housing alone had missed the parts mounted on it.

I compare the original vertex and index data, decode the new ranges group by group, then rotate and zoom in game. For the final check, pick a ship known to share the fitting and compare the same view before installation, with the mod and after removal. Seeing the skin on another player's Rhode Island on my computer is a different issue from coloring another ship class.

## The two yellow and white capstans on the bow

In 20A1 I wanted to hide these two and keep their twins aft. I searched for `AM088` and checked the two symmetric geometry centers. I removed only the render references in Bow's four levels and kept the geometry. There are three names across four levels because the last two share a name. Deduplicating by name would miss a level. I only have an offline check for this change.

---

[Previous](07-veil.md) · [Contents](README.md) · [Next](09-motion.md)
