# 09 · Exhaust direction and actual ship speed

[简体中文](../09-motion.md) · [Contents](README.md)

In exhaust test 16, white particles from the aft funnel drifted downward. The replay displayed the engine telegraph and actual speed together in the lower left corner, allowing comparison of particle direction before and after the astern order.

| Battle clock | Speed | Aft funnel |
|---|---:|---|
| 29:24 | +41.9 kt | Specks trailed aft |
| 28:59 | +25.1 kt | Astern ordered, still trailing aft |
| 28:34 | −3.5 kt | Specks streamed toward the bow and fell |

At 28:59 the ship was still moving ahead at 25.1 kt after the astern order. Particles continued to trail aft. By 28:34 speed had reached −3.5 kt and the particles moved toward the bow. Direction matched the sign of actual speed at all three samples. These observations establish neither the smoothness of the transition through zero nor a direct speed input to the effect.

## Animation and event delivery

Static star cards marked the outlets while the stock black smoke continued to emit. In the looping version, entire batches shrank and reset together, interrupting the plume. Staggered emission reduced the gaps but the animation kept its original direction when reversing.

The V6.4 stern experiment reused propeller event names. V6.8 and V6.9 added Ahead and Astern branches for exhaust. Forcing Astern checked animation direction without confirming event delivery to the hull section during normal play. Without an event, the configured two-second blend cannot start. The stock arc in exhaust test 02 moved in the intended direction, so subsequent appearance tests retained that call.

Exhaust build B prevented the ship from loading in port and blocked battle entry. Restoring a working combination resolved the issue without isolating a single field. In similar cases, roll back first and continue testing in port and with a replay from the same build.

For a repeat test, keep both outlets and the speed indicator in a fixed view through forward motion, a stop, reverse and forward motion again. A snow-free map helps distinguish background particles from stars emitted at the funnels.

---

[Previous](08-fittings.md) · [Contents](README.md) · [Next](10-prototypes.md)
