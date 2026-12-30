# 08 · Ship-specific materials and shared fittings

[简体中文](../08-fittings.md) · [Contents](README.md)

An early shared texture override applied Rhode Island's colors to other ships using the same radar fittings. Removing the override restored the original colors on some of Rhode Island's radars as well.

Separate static structures from rotating components before tracing the radar. The antenna, bracket and director may belong to different models. Wirework and solid surfaces can also use different materials. Trace each group through the following references.

`visual → LOD → RenderSet → material identifier → mfm → texture`

V6.2 transformed selected fixed fittings into the relevant hull section's coordinate system, organized ship-specific geometry by original LOD and material, and removed shared texture overrides. Rotating fittings retained their motion hierarchy. Baking them into the static hull would prevent them from following the pivot.

V7.1 checked material bindings at the nearest two levels of `AD003_Director_Mk51.visual`. V7.2 added four attachments to Rhode Island's own Mk38 and Mk37 director models, covering parts missed by the earlier housing-only change.

Compare vertex and index data for the original groups, decode each new range and check rotation and LOD changes in game. Use identical views of another ship known to share the fitting before installation, after installation and after removal. A ship-specific skin may still appear locally on other players' Rhode Islands.

## Hiding the bow capstans

20A1 hid the two yellow and white bow capstans while retaining the matching stern fittings. The search used `AM088` and the symmetric geometry centers to identify the groups. Only the corresponding render references were removed across Bow's four levels. The underlying geometry remains. The last two levels share a name, giving three names across four levels. Check each level individually. This change received offline verification only.

---

[Previous](07-veil.md) · [Contents](README.md) · [Next](09-motion.md)
