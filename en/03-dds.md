# 03 · DDS texture fragments and material errors

[简体中文](../03-dds.md) · [Contents](README.md)

The main turrets and stern aircraft catapults both rendered red. Their shared ability to rotate initially drew attention to the rotation settings. The investigation then checked whether the DDS files referenced by the materials could decode at every resolution after relocation to the ship-specific directory.

The V5.9 script found the `QHDD` marker at byte offsets 36–39 (counting from 0) in several DDS files. Some samples stored high-resolution mip levels in separate files with the same base name. Copying the main file alone can omit those levels. Clearing the marker cannot restore missing image data.

## Reassembly and size checks

Follow the material references to the main DDS and its fragments. Check the pixel format and DX10 extension header. Assemble matching mip levels in descending resolution, update the width, height and mip count, then decode the resulting file again.

For these block-compressed textures, BC1 uses 8 bytes per block and BC3 uses 16. Each level occupies at least one block.

`bytes per level = max(1, ceil(w/4)) × max(1, ceil(h/4)) × bytes per block`

Add the 128-byte standard header to the sum of the level sizes, plus 20 bytes if the DX10 extension is present.

The turret colors returned to normal in subsequent game tests with the original rotation settings intact. Several materials changed together without individual rollback tests, so the results cannot attribute every red material to missing QHDD fragments.

## Gray base color on the side ribbons

The ribbons still appeared gray in daylight with emission disabled. V5.9 retained the hull region of the `SilkHull` atlas and restored the earlier ribbon colors in a separate region with an independent emission mask. Normals, occlusion and all mip levels follow the same layout. Extending edge pixels beyond the UV islands reduces color bleeding at distance. After correcting the base color, restore emission and check the night view.

---

[Previous](02-attachment.md) · [Contents](README.md) · [Next](04-flow.md)
