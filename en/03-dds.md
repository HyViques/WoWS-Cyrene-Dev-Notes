# 03 · Red turrets, red catapults, one misleading clue

[简体中文](../03-dds.md) · [Contents](README.md)

The main turrets turned red. So did the aircraft catapults aft. Both rotate, which sent me looking for special handling for rotating parts. A more useful question turned out to be whether I could take the DDS named by the material out of its original folder and still decode the full image.

The V5.9 script found `QHDD` at zero-based byte offsets 36–39 in some DDS files. Some of the largest mip levels lived in separate files with the same base name. Copying just the main file into Rhode Island's folder could leave those levels behind. Clearing four bytes wouldn't bring the pixels back.

I followed each material path, checked the pixel format and DX10 header, assembled matching levels from largest to smallest, then updated the dimensions and mip count. I reopened the result in a decoder. For these block-compressed textures I could also check the size by hand.

`bytes per level = max(1, ceil(w/4)) × max(1, ceil(h/4)) × bytes per block`

BC1 uses 8 bytes per block and BC3 uses 16. Add the levels, then 128 bytes for the header and another 20 for a DX10 extension if present. Even the last tiny mip takes a whole block.

The turrets had their colors back in later game captures with the rotation setup untouched. I changed several materials together, so the red appearance alone doesn't identify a QHDD issue.

## The ribbons looked washed out in the same shot

With emission off, the ribbons already looked gray in daylight. Adding light just made them whiter. In V5.9 I kept the hull region of the `SilkHull` atlas and put the earlier ribbon colors and a separate emission mask in the other region. The normals, occlusion and smaller mips all need the same layout. Padding the islands keeps distant samples from picking up the neighboring color. Only then did I turn emission back on for a night check.

---

[Previous](02-attachment.md) · [Contents](README.md) · [Next](04-flow.md)
