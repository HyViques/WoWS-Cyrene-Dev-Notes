# 14 · The shells went broadside. The turrets snapped forward.

[简体中文](../14-muzzle.md) · [Contents](README.md)

I trained the main battery over the side and fired. The instant the custom flash appeared, the turrets snapped straight ahead and then jumped back on target. The shells kept going exactly where I'd aimed.

I never fixed this. Standard Rhode Island, `PASB720_Rhode_Island`, is back on stock gunfire. If you're about to attach a state machine to a turret, take a look at test J first.

## A turret that snapped even while asleep

I wanted a pink flash, ice-blue arcs and lilac smoke. I suspected the animation was writing the default orientation back to the turret, so I started taking the firing sequence apart.

| Muzzle test | What remained | Firing over the side |
|---|---|---|
| E, F | E removed particles. F replaced playback with sleep too | Both snapped. Neither showed a custom flash |
| G | Idle only, both firing trigger declarations removed | No snap |
| H | Only `shoot` | No snap, no custom flash |
| I | Only `RollBack` | Custom flash and snap |
| J | `RollBack` declared, sleep only, no transitions or particle sequence | Still snapped |
| K | Sequences for both idle and firing | Still snapped |

J reproduced the problem without a custom keyframe writing zero rotation to the turret. In this particular gun setup, keeping the declaration alone was enough. I don't know which part of the client takes over the pose on the firing frame.

Rhode Island's stock `AGM069_14in50_Mk11_Quad.model` has `animationsCount` set to 0. The special AGM170 turret I found has its own RollBack state machine, an animation with Rotate_X and Rotate_Y, and a separate shotEffect. Borrowing the trigger name didn't give the ordinary turret any of those accompanying motions.

## Why there was a propeller on the turret

It made a handy marker. Turn the guns and see what follows. Here's a simplified stock hierarchy. The effect point and recoil node are siblings.

    Scene Root
      Root
        Rotate_Y
          Rotate_X
            HP_gunFireEffect
            Roll_Back1
              HP_gunFire1 … HP_gunFire4

M and N tried the skeleton extender and the visual respectively. Only the bow control appeared. O finally put a propeller above the turret through a looping gun sequence. I turned the turret and the propeller stayed behind. P added an attach track to `Root|Rotate_Y` and the marker followed the traverse.

In Q I attached continuous smoke to `Root|HP_gunFireEffect`. It followed traverse too. Stock gunfire followed elevation, but I didn't establish how accurately the custom smoke tracked elevation. Continuous smoke also gets to skip the hard part of a muzzle flash. It never has to wait for a shot.

R and S put an independent state machine on a child model in the sequence. Only the outer marker showed up. In T the gun used the same state machine directly and the inner marker appeared. Seeing the child model tells me very little about whether its animation runs or whether it receives a firing event.

## Florida uses AGM069 too

I looked up `HP_AGM_1` through `HP_AGM_3` under `A_Artillery`. All three ships had `miscFilterMode` set to false. The numbers below count entries in `miscFilter`.

| Ship | No. 1 | No. 2 | No. 3 |
|---|---:|---:|---:|
| Rhode Island | 0 | 0 | 0 |
| Black Rhode Island | 0 | 0 | 0 |
| Florida | 2 | 11 | 8 |

All three standard Rhode Island mounts also had empty `customMiscs`. Some special skins name turret attachments in `nodesConfig` through `customMiscs.battle`, with `shoot` declared in the attachment's own state machine. That's why I suspect attachment filtering. I have no runtime trace showing what the controller rejected.

## The last attempt used animatedMiscs.xml

The stock table had 19 entries. I found a delayed effect on a port idle action and a battleStart example for `WM222_Dancer`. I couldn't find a shoot example to follow.

V tried an idle action on a numbered propeller instance. W1 used two unnumbered types and registered only one. Both appeared over the bow, neither over the turrets. With the ship stopped I saw no rotation or smoke. X changed only the action type from idle to battleStart. Nothing visible happened at battle start. The stock WM222 uses battleStart for both the action and the trigger. My propeller requested forward. X can't tell us whether the client ignored the XML. I prepared a stock control for Y but never tested it in game.

Special skins also have a `peculiarityEffects` mapping. I could read back an edited parameter copy offline. I stopped there because this approach needed a full GameParams override.

If you find a stock attachment that receives individual firing events on one ship, I'd love to see the build number and field paths in an issue. The most useful clip would show a single turret firing broadside, then a salvo, at two elevations. Keep the mount, barrels, flash and shell trajectory in frame. Finally check Florida for any changes to the shared turret.

On cleanup I restored two skeleton extenders and removed seven extra files, including XML, sequences, state machines and a test model. Copying the old build over the experiment would have left all seven behind.

---

[Previous](13-wake.md) · [Contents](README.md)
