# 10 · Particle prototype registration and external overrides

[简体中文](../10-prototypes.md) · [Contents](README.md)

In exhaust test 12A the forward funnel showed a yellow and black warning graphic while the aft funnel worked normally. In the 13 series the forward outlet showed no effect, the warning graphic or the original blue effect after a restart. The intended pink effect did not appear consistently. The graphic alone cannot distinguish a path lookup failure, prototype parsing error or missing external texture.

## Paired funnel test

The aft funnel retained its original configuration. Only the forward sequence changed. The procedure separated three checks.

1. Switch the forward outlet to another existing stock preset to check particle playback from the sequence.
2. Assign the test preset a distinctive color and check the forward outlet before and after rollback.
3. Remove the global database copy, retain only the ship-specific reference and independent files, then restart and check the color again.

Neither 12A nor 13 passed the third check. In 17C and 18.2, white specks near the plume were also visible in the background away from the ship. They were scene snow and provided no evidence of star emission.

## XML paths and binary prototypes

Of 2,055 sequences scanned, 482 contained recognizable particle paths. All 1,399 recorded XML path references matched prototypes in the stock database. The scan covered identifiable plain-text references only. A standalone `helpers/particles/sfx_fail.xml` also exists in the packages. Its presence does not establish automatic registration of new files in that directory.

In the [tested revision of Wows_Paragrams_Unpack](https://github.com/walksQAQ/Wows_Paragrams_Unpack/tree/e16375019d873a47c701b32ff370f475a451706c/uncode_assets), `fx.py` uses `decode_effect_data` to read effects, `encode_region` to write system regions and `encode_metadata_region` to write metadata regions. The high and low regions contain quality-specific data, with shared metadata in shared.

Preserve the original structure, unknown bytes and relative offsets. Compare an unchanged round trip byte for byte before editing a single value and decoding again. Formatted XML omits some layout information. The review found no interface for rebuilding an entire EffectPrototype losslessly from formatted text and registering a new path. Registration by adding an idx or pkg alone remains unverified.

---

[Previous](09-motion.md) · [Contents](README.md) · [Next](11-exhaust.md)
