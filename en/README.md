# Rhode Island · Building the Cyrene skin

[简体中文](../README.md) · [All 14 chapters](ALL.md) · [Test sheet](TESTS.md)

While working on this ship I put propellers on the turrets, got a hazard sign over a funnel and mistook falling snow for my own star effect. These are my notes on how I got there, what I changed and what I still can't explain.

If parts vanish when you zoom out, start with [the five LOD tests in chapter 6](06-lod.md). For a wake of your own, see [the anchor layout in chapter 13](13-wake.md). I left [the gunfire experiment in chapter 14](14-muzzle.md) open when the turrets kept snapping forward. I'd love to hear about a working example.

I used World of Warships, WG Windows build `13699633`. Test labels repeat across chapters, so please include the chapter when referring to build 02 or J. Later clients may use different names and attachment points.

## Chapters

- [01 · The pattern broke when I turned the guns](01-design.md)
- [02 · Why Rhode Island has two IDs in the same mod](02-attachment.md)
- [03 · Red turrets, red catapults, one misleading clue](03-dds.md)
- [04 · Two rectangles on the hull. Only one moved.](04-flow.md)
- [05 · Jagged highlights on the turret sides](05-turrets.md)
- [06 · Two ribbons on Bow, only one left on screen](06-lod.md)
- [07 · The veil swung left. The stars stayed put.](07-veil.md)
- [08 · Finding Rhode Island's pink radar on another ship](08-fittings.md)
- [09 · Astern on the telegraph, exhaust still trailing aft](09-motion.md)
- [10 · A hazard sign over the forward funnel](10-prototypes.md)
- [11 · I liked the stars in 15.2. I shipped lilac exhaust.](11-exhaust.md)
- [12 · I installed 17C. Parts of 16C were still there.](12-release.md)
- [13 · Spreading out the string of pearls behind the stern](13-wake.md)
- [14 · The shells went broadside. The turrets snapped forward.](14-muzzle.md)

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
