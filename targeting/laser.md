---
title: Laser
lead: "The laser designator in the FLIR turret, its channels and codes, the laser spot tracker, and how they work with the Hellfire and the APKWS."
keywords: [laser, designator, lrfd, lase, lst, laser spot tracker, auto, manual, channel, code, 1111, buddy lase, lrd lase des, izlid]
seats: [PLT, CPLT]
---

The laser designator and the laser spot tracker are part of the FLIR turret and point where the camera points. They are fitted to the MH-60M, the MH-60M DAP and the HH-60G/M Pavehawk. Their channels are set on the laser page of the [FLIR Page]({{ '/displays/mfd/flir/' | relative_url }}).

## Laser Designator (LRFD) {#lrfd}

The designator puts a coded laser spot where the FLIR crosshair is. Laser-guided weapons on the same code fly to the spot.

1. Deploy the FLIR and put it on the target. See [FLIR]({{ '/targeting/flir/' | relative_url }}).
2. Set Master Arm to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).
3. Press **Fire Laser [TOGGLE]** to switch the laser on or off, or hold **Fire Laser [HOLD]**.
{: .steps}

The laser keybinds work only when:

- you are in the pilot or the copilot seat;
- Master Arm is set to arm; and
- a pilot is in the pilot seat. The laser is the pilot's equipment, and the copilot fires it through the pilot.

Using the laser keybinds does not change the pilot's selected weapon or fire mode.

The copilot can also switch the laser on and off with the base game's **Command Fire** control while the FLIR picture is on one of their MFDs or in the fullscreen view. This control does not check Master Arm.

While the laser is on:

| Where | Indication |
| --- | --- |
| FLIR page | `LRD LASE DES`{: .mpd} |
| EICAS | The `LRD LASE DES`{: .mpd} advisory. See [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}). |
| Copilot's fullscreen view | `LRF ARMED`{: .mpd} |
| Helmet display (MH-60M, MH-60M DAP) | Four ticks around the FLIR triangle |

> The designator works for anyone: any laser-guided weapon on the designator's code guides on the spot, from this or another aircraft.
{: .warning}

### Range

> A laser rangefinder is not implemented yet in 0.8.0. Firing the laser does not measure a range.
{: .note}

The range shown on the FLIR page is the range to the point the camera is locked on. It is shown whether or not the laser is on. Lock the camera to read it. See [FLIR]({{ '/targeting/flir/' | relative_url }}#range).

## Channels and Codes {#codes}

Press `T6`{: .vab} `LSR MENU`{: .mpd} on the FLIR page to open the laser page.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-13f38d9cbb.png' | relative_url }}" alt="Laser page with the LRFD CHAN, LST CHAN and LST MODE keys and the channel table">

| Key | Label | Action |
| --- | --- | --- |
| `L1`{: .vab} | `LRFD CHAN`{: .mpd} | Changes the channel of the laser designator |
| `R1`{: .vab} | `LST CHAN`{: .mpd} | Changes the channel of the laser spot tracker |
| `R2`{: .vab} | `LST MODE`{: .mpd} | Changes the tracker mode: OFF, MANUAL, AUTO |
| `T1`{: .vab} | `WPNS MENU`{: .mpd} | Opens the weapons page |
| `T6`{: .vab} | `DCLT PAGE`{: .mpd} | Goes back to the main page |

There are six channels. Each channel is one laser code. The table is also drawn on the page.

| Channel | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Code | 1111 | 1112 | 1113 | 1114 | 1115 | 1116 |

All channels start on A. The codes are fixed: you choose a channel, you cannot type a code.

## Laser Spot Tracker (LST) {#lst}

The laser spot tracker looks for a laser spot with the code of the LST channel. Somebody else can make that spot, for example a soldier with a laser designator set to the same code.

| Mode | What It Does |
| --- | --- |
| OFF | The tracker does not search |
| MANUAL | The tracker searches around where the camera looks. You keep control of the camera. |
| AUTO | The camera scans by itself, 30 degrees left and right of the nose, in four rows. |

Operation:

- The tracker searches around the camera's line of sight, out to 10 km.
- When AUTO is selected the camera takes about five seconds to move to the start of the scan. Each row takes about three seconds, and the rows are 5 degrees apart. The scan repeats until a spot is found or the mode is changed.
- When the tracker finds a spot, it geo-locks the camera on it and goes back to OFF. It does not keep following the spot. Select MANUAL or AUTO again to search again.
- The FLIR page shows `LST SEARCH ON`{: .mpd} while the tracker is searching.

## Coordination With Weapons and Other Units {#coordination}

| Weapon | Code It Looks For |
| --- | --- |
| AGM-114K, AGM-114N Hellfire | The channel set as `PRI CHAN`{: .mpd} on the weapons page |
| APKWS | The aircraft's designator code, the channel set as `LRFD CHAN`{: .mpd} |

- **Designating for your own Hellfire**: set `LRFD CHAN`{: .mpd} and `PRI CHAN`{: .mpd} to the same channel. With the default settings both are on A, code 1111, and the aircraft designates for its own missiles.
- **Designating for another unit**: set `LRFD CHAN`{: .mpd} to the code of that unit's weapon.
- **Firing a Hellfire at another unit's spot**: set `PRI CHAN`{: .mpd} to that unit's code. To put the FLIR on their spot, set `LST CHAN`{: .mpd} to the same code and select an LST mode.

See [AGM-114 Hellfire]({{ '/weapons/hellfire/' | relative_url }}) and [Hydra 70 Rockets]({{ '/weapons/rockets/' | relative_url }}#apkws) for the launch procedures.

## IZLID IR Pointer

The MH-60M and the MH-60M DAP also carry an IZLID infrared pointer. It is a separate device that marks a point for night vision goggles. It does not guide weapons and has no code. See [Night Vision]({{ '/targeting/nvs/' | relative_url }}#izlid).
