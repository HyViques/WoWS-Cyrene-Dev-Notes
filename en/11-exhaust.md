# 11 · I liked the stars in 15.2. I shipped lilac exhaust.

[简体中文](../11-exhaust.md) · [Contents](README.md)

The first time test 14 worked, the forward funnel was glaring pink and the aft one still had blue arcs. That was exactly the pair of colors I'd been waiting for.

I started with stock blue arcs on both funnels and loaded the experimental database copy. The ship loaded in port. Then I switched only the forward sequence to the edited preset. Two blue arcs told me the client could start. Pink ahead and blue aft showed that the forward outlet had picked up the edit.

## What worked in 15.2

Test 15 put stars on the forward funnel, with black smoke still mixed in from the arc template. I brought the smoke emission curve down to zero, kept the star system and extended it to the aft funnel. Both worked in game in 15.2. Both quality levels used world space, a velocity inheritance factor of 1 and a separate 6×6 star atlas.

Updates were the deal breaker. Even a small delta download left a full database at `res_mods/content/assets.bin` after installation. I'd have to check it again after each game update. Two authors could each change just one ship and still leave the player with two competing versions of the same file.

## One extra plume per outlet

The 16 series tackled particles falling down and only the aft outlet showing up. By 19A I still couldn't reproduce the full 15.2 star plume without the database override. The color was close, but I could barely see it. For the last comparison I changed just one sequence.

| Build | Presets per funnel | Total |
|---|---|---|
| 20B | Forcing | 2 |
| 20A | Forcing plus the regular version | 4, each on a separate node |

Both presets come from the `particles/vehicles/RunSmoke_big_Vulkan_StarTrek` family. Forcing is part of the resource name. In high and low I found a duration field of −1, world-space smoke and velocity inheritance of 1. Those fields don't give me a speed reading.

I kept the denser 20A with a few glints near the outlets and let the native effect carry the plume. Renaming `EP_Smoke_1/2` to suppress black smoke produced missing-anchor messages in the log. Port idle effects and the whistle may also use those points. If you reuse this approach, sound the horn, check damage and idle states, and look at the ship from a distance. Test the smoke screen consumable separately.

---

[Previous](10-prototypes.md) · [Contents](README.md) · [Next](12-release.md)
