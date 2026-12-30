# 12 · I installed 17C. Parts of 16C were still there.

[简体中文](../12-release.md) · [Contents](README.md)

I wanted a package I could extract straight over the last one. By then the two builds were mixed together and I couldn't give a useful answer to “Which version is installed?” Take a sequence that shipped in 16C and was dropped from 17C. Extract 17C ten times and the old sequence will still be on disk.

After that I started listing the paths found only in the previous build. I install the full package into an empty folder and compare it with an upgraded installation, checking paths and SHA-256 hashes. Shared textures, global databases and loaders deserve a close look. Before removing a leftover, confirm who put it there and match the old hash. I leave files someone else has changed alone.

## Counting files in 20A1-R2

The archive had 479 entries. Subtract the installer and instructions and you get 477 installed files. Of those, 467 lived in Rhode Island's private directory, 9 were dedicated animation resources and one was a shared loader. A path list can catch a stray global override. It can't tell you everything a material references at runtime.

A few details from the installer are worth keeping.

- The player selects the game root. Under bin, the installer picks the highest numbered directory containing the executable, indices and res. A preloaded update can be ahead of the launcher, so I show the target path.
- R2 starts in English with a Chinese option. It preserves an existing `PnFModsLoader.py`. For the other files it skips identical copies and updates changed ones.
- Keeping a backup is opt-in. Temporary rollback still handles failed writes. I tested locked files, damaged archives, undo after edits and repeat installs in temporary folders. I haven't tested a power loss.

## What goes in the public repository?

I keep the notes, the inspection tool and the playable package separate. The first two are here. While review is pending, the installer package, download links and patches capable of reconstructing the package stay private. My submission notes cover the changed exhaust anchors, tested build, unsigned installer and outstanding checks.

Even with my own models I still have to check permissions for outside textures and tools. Before submitting, I check the [WG mod policy](https://www.wargaming.net/support/en/products/wows/article/10720/) and [player content policy](https://legal.wargaming.net/en/user-documents/content-policies/player-content-policy) for the independence notice, third-party assets and AI input terms.

---

[Previous](11-exhaust.md) · [Contents](README.md) · [Next](13-wake.md)
