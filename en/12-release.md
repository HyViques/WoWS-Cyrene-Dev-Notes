# 12 · Mod update cleanup and installer verification

[简体中文](../12-release.md) · [Contents](README.md)

Installing 17C over 16C left files from the earlier build. A sequence included in 16C and omitted from 17C remains on disk regardless of how many times 17C is extracted.

An update manifest should list added, modified and removed paths. Install the complete package in an empty directory and compare it with an upgraded installation by path and SHA-256. Check shared textures, global databases and loaders in particular. Remove only files of confirmed origin that match the previous build's hashes. Preserve unrelated files and user modifications.

## 20A1-R2 inventory

The archive contained 479 entries. Excluding the installer and instructions left 477 installed files, comprising 467 in Rhode Island's private directory, 9 dedicated animation resources and one shared loader. A path inventory identifies global overrides. Shared material dependencies still require inspection of runtime references.

## Installation and rollback

After the player selects the game root, the installer chooses the highest numbered directory under bin containing the executable, indices and res. A preloaded build may be newer than the one in use, so the installer displays the target path for verification.

R2 defaults to English and offers Chinese. It preserves an existing `PnFModsLoader.py`. For other files, it skips identical copies and updates changed content.

Persistent backups are opt-in. Temporary rollback remains available for failed writes. Temporary-directory tests covered locked files, damaged archives, undo after edits and repeated installation. Recovery after a power loss remains untested.

## Public documentation and review materials

Development notes, inspection tools and installable packages are managed separately. Only the first two are public here. Packages, download links and patches capable of reconstructing the package remain private during review. Submission notes should identify changes to exhaust anchors, the tested build, the unsigned installer and outstanding checks.

Check permissions separately for models, external textures and tools. Before submission, consult the [WG mod policy](https://www.wargaming.net/support/en/products/wows/article/10720/) and [player content policy](https://legal.wargaming.net/en/user-documents/content-policies/player-content-policy) regarding independence notices, third-party assets and AI input terms.

---

[Previous](11-exhaust.md) · [Contents](README.md) · [Next](13-wake.md)
