# 14 · Turret orientation during broadside fire

[简体中文](../14-muzzle.md) · [Contents](README.md)

When firing over the side, the turret model briefly returned to its default bearing as the custom flash appeared, then resumed the aimed bearing. Shells continued along the original line of aim.

The issue remains unresolved. Standard Rhode Island, `PASB720_Rhode_Island`, has reverted to the stock gunfire configuration.

## Firing trigger comparison

The initial effect combined a pink flash, ice-blue arcs and lilac smoke. The first hypothesis was that the firing animation restored the default turret orientation. Successive tests removed particles, actions and state transitions while observing broadside fire.

| Muzzle test | State machine configuration | Broadside test |
|---|---|---|
| E, F | E removed particles. F also replaced playback with sleep | Both snapped without a custom flash |
| G | Idle only, both firing trigger declarations removed | No snap |
| H | Only `shoot` | No snap, no custom flash |
| I | Only `RollBack` | Custom flash and snap |
| J | `RollBack` declared, sleep only, no transitions or particle sequence | Still snapped |
| K | Sequences for both idle and firing | Still snapped |

Test J reproduced the snap without custom rotation keyframes. In this gun configuration, retaining the `RollBack` declaration alone was sufficient to reproduce the fault. How the client handles turret orientation at the instant of firing remains unknown.

Rhode Island's stock `AGM069_14in50_Mk11_Quad.model` has an `animationsCount` of 0. The special AGM170 turret has a dedicated RollBack state machine, animation involving Rotate_X and Rotate_Y, and a separate shotEffect configuration. The different resources and trigger conditions limit what can be inferred from a matching trigger name.

## Attachment tracking and firing events

A propeller model served as a position marker during turret traverse. In the simplified stock hierarchy below, the muzzle effect point and recoil node are siblings.

    Scene Root
      Root
        Rotate_Y
          Rotate_X
            HP_gunFireEffect
            Roll_Back1
              HP_gunFire1 … HP_gunFire4

M and N placed anchors in the skeleton extender and visual respectively. Only the bow control appeared. In O a looping gun sequence displayed the marker above the turret, but it stayed in place during traverse. In P an attach track targeting `Root|Rotate_Y` made the marker follow traverse.

In Q continuous smoke attached to `Root|HP_gunFireEffect` also followed traverse. Stock gunfire tracked elevation in game. The elevation accuracy of the custom smoke has not been verified separately. Continuous playback cannot establish delivery of individual firing events.

R and S assigned an independent state machine to a child model in the sequence. Only the outer marker appeared. In T the internal marker appeared when the same state machine was assigned directly to the gun. Child model visibility alone cannot establish whether its state machine ran or received a firing event.

## Attachment settings on ships sharing AGM069

The comparison covered `HP_AGM_1` through `HP_AGM_3` under `A_Artillery` on three ships. All mounts had `miscFilterMode` set to false. The table counts `miscFilter` entries. Runtime attachment counts were not measured.

| Ship | No. 1 | No. 2 | No. 3 |
|---|---:|---:|---:|
| Rhode Island | 0 | 0 | 0 |
| Black Rhode Island | 0 | 0 | 0 |
| Florida | 2 | 11 | 8 |

All three standard Rhode Island mounts had empty `customMiscs`. Some special skins specify turret attachments through `customMiscs.battle` in `nodesConfig`. The attachments' own state machines declare `shoot`. These configurations suggest a possible filtering mechanism. Without runtime controller records, the effect of an empty list remains unconfirmed.

## animatedMiscs.xml and stock mappings

The 19 stock entries included a delayed effect on a port idle action and a battleStart example for `WM222_Dancer`. No directly comparable shoot configuration was found.

V tested an idle action on a numbered propeller instance. W1 used two unnumbered propeller types and registered one. Both markers appeared over the bow and neither appeared on the turrets. No rotation or smoke was visible while stationary. X changed only the action type from idle to battleStart. No visible response occurred at battle start. Stock WM222 uses battleStart for both the action and trigger, whereas the experiment requested forward. X therefore cannot determine whether the client read the XML. A stock control was prepared for Y but never tested in game.

Special skins also use a `peculiarityEffects` mapping. The edited parameter copy could be read back offline. The approach required a full GameParams override, so no in-game trial followed.

## Further testing and rollback

A useful reference would be a native attachment that receives individual firing events. Please include the build and field paths with any example. Test a single turret broadside followed by a salvo, using near and distant targets to vary elevation. Record the mount, barrels, flash position and trajectory together. Then check Florida for effects on the shared AGM069 turret.

Rollback restored two skeleton extenders and removed seven additional files, including XML, sequences, state machines and a test model. Reinstalling the previous version alone would leave those files in place.

---

[Previous](13-wake.md) · [Contents](README.md)
