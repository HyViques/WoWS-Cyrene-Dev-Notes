# 11 · Exhaust presets and database override risks

[简体中文](../11-exhaust.md) · [Contents](README.md)

Exhaust test 14 first loaded the experimental database copy with stock blue arcs on both funnels and confirmed that the ship loaded in port. Only the forward sequence was then switched to the edited preset. The forward effect turned pink while the aft one stayed blue, confirming that the forward outlet used the edited effect.

## Dual-funnel stars in 15.2

In test 15 the forward stars still contained black smoke from the arc template. Setting the smoke emission curve to zero retained the star system. The same change was then applied aft. Both outlets passed the 15.2 in-game test. Both quality levels used world space and a velocity inheritance factor of 1. The stars used a separate 6×6 atlas.

Maintenance costs ruled out this approach for distribution. Even a delta download required a full database copy at `res_mods/content/assets.bin` after installation, with renewed checks after each game update. If two mods override that path, installing one over the other leaves only one database, even when they modify different ships.

## Exhaust without a database override

The 16 series addressed falling particles and the missing forward plume. By 19A the full 15.2 star plume still could not be reproduced without a database override. The color was close to the target but the plume was too transparent. Builds 20A and 20B differed only in one sequence to compare density.

| Build | Presets per funnel | Total |
|---|---|---|
| 20B | Forcing | 2 |
| 20A | Forcing plus the regular version | 4, each on a separate node |

Both used the `particles/vehicles/RunSmoke_big_Vulkan_StarTrek` family. Forcing is part of the resource name. Both the regular and Forcing presets had a duration field of −1 in high and low, world-space smoke and velocity inheritance of 1. These fields do not provide a speed reading.

The denser 20A retained a few stars near the outlets and used native plume motion. Renaming `EP_Smoke_1/2` to suppress black smoke produced missing-anchor log entries. Port idle and whistle effects may share these nodes. Further checks should cover the whistle, damage, idle and distant views. Test the smoke screen consumable separately.

---

[Previous](10-prototypes.md) · [Contents](README.md) · [Next](12-release.md)
