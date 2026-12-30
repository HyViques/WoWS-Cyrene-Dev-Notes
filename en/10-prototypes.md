# 10 · A hazard sign over the forward funnel

[简体中文](../10-prototypes.md) · [Contents](README.md)

In exhaust test 12A the aft funnel worked and a huge yellow and black sign stood over the forward one. In the 13 series I got a blank outlet, the sign again and, after one restart, two perfectly normal blue plumes. The one I'd changed was supposed to be pink.

I left the aft funnel alone for comparison. Switching the forward one to another built-in preset showed that the sequence could call a particle effect. Copying the preset to a new path left two more questions.

- Did the client read my changes? Give the forward plume a distinctive color and check that it disappears on rollback.
- Remove the global database copy, keep only the ship reference and private files, then restart. Does that color survive?

Neither 12A nor 13 passed the second test. The sign alone couldn't distinguish a missing path, a prototype that failed to parse or an external texture that failed to load. Later, in 17C and 18.2, we saw white specks in blue smoke. Pan away from the ship and the same snow was falling over the water.

## Those names ending in .xml

Of 2,055 sequences I scanned, 482 contained recognizable particle paths. All 1,399 XML references I counted had corresponding prototypes in the stock database. That count covers readable strings only. A standalone `helpers/particles/sfx_fail.xml` also exists in the packages. Its presence doesn't tell us whether the game looks for new files beside it.

I used [this revision of Wows_Paragrams_Unpack](https://github.com/walksQAQ/Wows_Paragrams_Unpack/tree/e16375019d873a47c701b32ff370f475a451706c/uncode_assets). In `fx.py`, `decode_effect_data` reads effects, `encode_region` writes a system region and `encode_metadata_region` writes the metadata region. The two quality levels are high and low, with common metadata in shared.

I'd keep the original structure, unknown bytes and relative offsets, compare an unchanged round trip byte for byte, then edit one value and decode again. The readable XML loses some layout information. In that revision I couldn't find an interface that could losslessly rebuild an entire EffectPrototype from the formatted text and register a new path. I couldn't verify registration by adding an idx or pkg alone either.

---

[Previous](09-motion.md) · [Contents](README.md) · [Next](11-exhaust.md)
