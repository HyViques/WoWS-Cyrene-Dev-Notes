# What did you see in game?

[简体中文](../TESTS.md) · [Contents](README.md)

Use the lines below for a single issue. Write “unknown” where needed. If a ribbon vanished as you zoomed out, knowing which ribbon stayed visible helps more than a guessed switching distance.

- Client branch and build, graphics settings, port or replay version
- Installed build and hash, other mods, full restart or not
- Affected part and control, nodes, LODs, materials
- Working theory and an observation that would rule it out
- One change, files actually changed, rollback steps
- Expected and observed behavior, video timestamps, anything out of frame
- Results after rollback and after reinstalling
- What you read in files, saw in game or still suspect

## Pick the checks that apply

| Area | Try | Watch for |
|---|---|---|
| Loading | Cold start, switch ships in port, play a replay | Roll back on stalls, crashes or placeholders |
| Ribbons | Zoom both sides, orbit just inside and outside the threshold | Whole groups disappearing or flickering |
| Guns | Broadside single turret then salvo, vary elevation, backlight stripes | Snapping, detached fittings, shimmering edges |
| Light pulse | Lock exposure and follow one crest past three sections | Lit rectangles, reversal, jumps |
| Mast veil | Record a cycle with two seconds either side | Floating stars, reset jumps, frozen LODs |
| Exhaust | Reverse twice with both outlets visible | Missing plume, gaps, black smoke, falling particles |
| Wake | Stop, accelerate, turn and reverse on a snow-free map | New stars after stopping, missing foam |
| Isolation | Ships sharing fittings, friendly and enemy sister ships, horn and damage states | Color leaks, lost effects, reduced readability |
| Installer | Fresh install, upgrade, repeat, existing loader, locked files, undo | Wrong deletions, leftovers, unrelated overwrites |

For exhaust, log a row every half second and inspect individual frames as actual speed crosses zero.

| Time | Telegraph | Signed speed | Forward | Aft | Background particles | Gap duration |
|---|---|---|---|---|---|---|
| Fill in | | | | | | |
