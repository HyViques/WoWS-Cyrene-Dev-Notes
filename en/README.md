# Rhode Island Cyrene skin development research notes

[简体中文](../README.md) · [Collected chapters](ALL.md) · [Test records](TESTS.md)

These notes cover resource structure, texture processing, model attachments, particle effects and in-game tests for the Rhode Island Cyrene skin. Each chapter distinguishes observed behavior from proposed explanations and outstanding tests.

Topics include [LOD comparisons in chapter 06](06-lod.md), [wake emitters and animation in chapter 13](13-wake.md) and [turret orientation during firing in chapter 14](14-muzzle.md).

The tests used World of Warships WG Windows build `13699633`. Test identifiers are local to each chapter. Include the chapter when citing a test. Resource names, structures and attachment points may vary by build.

## Contents

- [01 · UV continuity across turret surfaces](01-design.md)
- [02 · Rhode Island resource names and attachment coordinates](02-attachment.md)
- [03 · DDS texture fragments and material errors](03-dds.md)
- [04 · Hull texture patches and longitudinal light animation](04-flow.md)
- [05 · Antialiasing emissive stripes on turret sides](05-turrets.md)
- [06 · Ribbon visibility across hull LODs](06-lod.md)
- [07 · Tracking stars on a skeletal mesh veil](07-veil.md)
- [08 · Ship-specific materials and shared fittings](08-fittings.md)
- [09 · Exhaust direction and actual ship speed](09-motion.md)
- [10 · Particle prototype registration and external overrides](10-prototypes.md)
- [11 · Exhaust presets and database override risks](11-exhaust.md)
- [12 · Mod update cleanup and installer verification](12-release.md)
- [13 · Stern wake emitter placement and animation tests](13-wake.md)
- [14 · Turret orientation during broadside fire](14-muzzle.md)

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
