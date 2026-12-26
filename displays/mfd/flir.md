---
title: FLIR Page
lead: The FLIR display page on the MFD, with its stowed, main, laser and weapons formats, their symbology and their bezel keys.
keywords: [flir, camera, video, gnd stab, pnt trk, lrfd, lst, laser page, weapons page, wpn ctrl, deploy flir, heading tape, elevation tape]
seats: [PLT, CPLT]
---

The FLIR page shows the picture of the Forward Looking InfraRed camera, a turret camera under the nose, with its symbology. This page describes the display. Operating the camera is described in [FLIR]({{ '/targeting/flir/' | relative_url }}), and the laser in [Laser]({{ '/targeting/laser/' | relative_url }}).

## Aircraft With a FLIR

| Aircraft | FLIR Camera |
| --- | --- |
| MH-60M, MH-60M DAP | Yes |
| MH-60S Knighthawk (all versions) | Yes |
| HH-60G/M Pavehawk | Yes |
| UH-60M, UH-60M Slick, HH-60M MEDEVAC, S-70i | No |

Only the pilot and the copilot can see and use the FLIR page. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

## Opening the Page

1. Select the TAC page with `B5`{: .vab} (`TAC`{: .mpd}) on one of your MFDs.
2. Press `B4`{: .vab} (`FLIR`{: .mpd}).
{: .steps}

The same camera picture shows on every MFD that is on the FLIR page. The picture keeps its proportions on any monitor, including ultrawide. To leave the page, press a [page key]({{ '/displays/mfd/' | relative_url }}#page-keys) on the bottom row.

The page has four formats:

| Format | Shown When |
| --- | --- |
| [Stowed](#stowed-format) | The camera is not deployed |
| [Main](#main-format) | The camera is deployed |
| [Laser](#laser-format) | `LSR MENU`{: .mpd} is pressed |
| [Weapons](#weapons-format) | `WPNS MENU`{: .mpd} is pressed |

## Stowed Format

The camera starts stowed. The page is black and reads `FLIR STOWED`{: .mpd} and `PRESS DEPLOY TO PREPARE FLIR PAYLOAD`{: .mpd}.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-030d0cb3ad.png' | relative_url }}" alt="FLIR page with the camera stowed and the DEPLOY FLIR key at T1">

| Key | Label | Function |
| --- | --- | --- |
| `T1`{: .vab} | `DEPLOY FLIR`{: .mpd} | Deploys the camera |

After `DEPLOY FLIR`{: .mpd} is pressed, the page reads `PREPARING PAYLOAD`{: .mpd} with the seconds left. It takes 20 seconds. The MFD changes to the main format when the camera is ready.

## Main Format

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-7159cfa596.png' | relative_url }}" alt="Main FLIR page with the heading tape, elevation tape, status boxes and bezel key labels">

### Keys

| Key | Label | Function |
| --- | --- | --- |
| `T1`{: .vab} | `WPNS MENU`{: .mpd} | Opens the [weapons format](#weapons-format) |
| `T6`{: .vab} | `LSR MENU`{: .mpd} | Opens the [laser format](#laser-format) |
| `R5`{: .vab} | `SLEW WAYPT`{: .mpd} | Locks the camera on the current waypoint |
| `R6`{: .vab} | `CREATE WAYPT`{: .mpd} | Makes a waypoint at the point the camera is locked on. Nothing happens if the camera is not locked. |

### Symbology

| Item | Meaning |
| --- | --- |
| Top tape | Camera direction left or right of the nose, from -90 to +90 degrees. The boxed number is the aircraft heading. |
| Left tape | Camera elevation, from +40 (up) to -90 (straight down) |
| Text line under the top tape | Shows only while the camera is locked: range to the lock point in metres, then its MGRS grid. If the lock point is within 30 m of a waypoint, the waypoint name follows. After a Hellfire launch it shows `HF TOF`{: .mpd} and the seconds to impact. |
| `LRFD`{: .mpd} box | The channel of the laser designator, A to F |
| `GND STAB`{: .mpd} | The camera is locked on a point or a target |
| `PNT TRK`{: .mpd} | The camera is following a vehicle or a person |
| `LRD LASE DES`{: .mpd} | The laser designator is on |
| `LST SEARCH ON`{: .mpd} | The laser spot tracker is searching |

The status boxes show in every format except the stowed one. The channel of the laser spot tracker is read on the laser format.

The camera states behind `GND STAB`{: .mpd} and `PNT TRK`{: .mpd}, slewing, zoom, vision modes and the fullscreen view are described in [FLIR]({{ '/targeting/flir/' | relative_url }}).

## Laser Format

Press `T6`{: .vab} (`LSR MENU`{: .mpd}) to open the laser format.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-13f38d9cbb.png' | relative_url }}" alt="Laser page with the LRFD CHAN, LST CHAN and LST MODE keys and the channel table">

| Key | Label | Function |
| --- | --- | --- |
| `L1`{: .vab} | `LRFD CHAN`{: .mpd} | Changes the channel of the laser designator |
| `R1`{: .vab} | `LST CHAN`{: .mpd} | Changes the channel of the laser spot tracker |
| `R2`{: .vab} | `LST MODE`{: .mpd} | Changes the tracker mode: `OFF`{: .mpd}, `MANUAL`{: .mpd}, `AUTO`{: .mpd} |
| `T1`{: .vab} | `WPNS MENU`{: .mpd} | Opens the weapons format |
| `T6`{: .vab} | `DCLT PAGE`{: .mpd} | Goes back to the main format |

The selected channel and mode are boxed beside each key. Each channel is a laser code. The table is drawn on the page:

| Channel | Code |
| --- | --- |
| A | 1111 |
| B | 1112 |
| C | 1113 |
| D | 1114 |
| E | 1115 |
| F | 1116 |

Using the designator and the spot tracker is described in [Laser]({{ '/targeting/laser/' | relative_url }}).

## Weapons Format

On the MH-60M DAP, `T1`{: .vab} (`WPNS MENU`{: .mpd}) opens the weapons format. It shows the pylons, the guns and the countermeasures over the camera picture.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cbdb6becdd.png' | relative_url }}" alt="Weapons page with the pylon picture and the PRI CHAN, ALT CHAN, TRAJ and WPN CTRL keys">

| Key | Label | Function |
| --- | --- | --- |
| `T1`{: .vab} | `DCLT PAGE`{: .mpd} | Goes back to the main format |
| `T6`{: .vab} | `LSR MENU`{: .mpd} | Opens the laser format |
| `R1`{: .vab} | `PRI CHAN`{: .mpd} | Changes the primary laser channel of the Hellfire |
| `R2`{: .vab} | `ALT CHAN`{: .mpd} | Changes the alternate laser channel of the Hellfire |
| `R3`{: .vab} | `TRAJ`{: .mpd} | Changes the launch trajectory: `LO`{: .mpd}, `DIR`{: .mpd}, `HI`{: .mpd} |
| `R6`{: .vab} | `WPN CTRL`{: .mpd} | Opens the weapon station control page |

`PRI CHAN`{: .mpd}, `ALT CHAN`{: .mpd} and `TRAJ`{: .mpd} show only while a missile is selected. The two channels never hold the same letter: if you step one onto the other's channel, they swap.

The lower part of the page is a picture of the aircraft's stores:

| Item | Meaning |
| --- | --- |
| `LSR`{: .mpd} | The laser designator |
| `GUNS`{: .mpd} | The rounds remaining |
| `CM`{: .mpd} | The countermeasures remaining |
| Pylon pictures | One for each loaded pylon. A gun shows `30`{: .mpd} and its rounds. A rocket pod shows its type code and the rockets left. A Hellfire rack shows one missile shape for each missile left. |
| Red triangle | The selected weapon |
| Red cross over a pylon | The station is hung |

Selecting and firing the weapons is described in [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}) and [AGM-114 Hellfire]({{ '/weapons/hellfire/' | relative_url }}).

> On the other aircraft with a FLIR, the `WPNS MENU`{: .mpd} key shows a page with no weapon symbology. Press `T1`{: .vab} again to go back.
{: .note}

### Weapon Station Control

`R6`{: .vab} (`WPN CTRL`{: .mpd}) opens the `WPN STN CONTROL ASSIGN`{: .mpd} page. It gives a pylon to the pilot or to the copilot.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cf1675a456.png' | relative_url }}" alt="Weapon station control page with PILOT and COPILOT keys for each pylon">

| Key | Label | Function |
| --- | --- | --- |
| `L1`{: .vab}, `L2`{: .vab} | `PILOT`{: .mpd}, `COPILOT`{: .mpd} | Gives the `LEFT INBOARD`{: .mpd} pylon to that seat |
| `R1`{: .vab}, `R2`{: .vab} | `PILOT`{: .mpd}, `COPILOT`{: .mpd} | Gives the `RIGHT INBOARD`{: .mpd} pylon to that seat |
| `L3`{: .vab}, `L4`{: .vab}, `R3`{: .vab}, `R4`{: .vab} | `PILOT`{: .mpd}, `COPILOT`{: .mpd} | `LEFT OUTBOARD`{: .mpd} and `RIGHT OUTBOARD`{: .mpd}. The DAP has inboard pylons only, so these keys do nothing. |
| `R5`{: .vab} | No label | Sets Master Arm to armed or safe |
| `R6`{: .vab} | `RETURN`{: .mpd} | Goes back to the weapons format |

## Damage

When the FLIR turret is damaged (more than 50 %), the page shows cracked glass and `FLIR FAIL`{: .mpd} in place of the picture. There is no EICAS message for it. See [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).

## Aircraft Without a FLIR

On aircraft without a FLIR turret, `B4`{: .vab} on the TAC page shows the picture of a fixed camera under the aircraft that looks straight down. It has no symbology and no keys of its own. Press a page key on the bottom row to leave it.

## Helmet Display

On the MH-60M and the MH-60M DAP, the [helmet display]({{ '/displays/hmd/' | relative_url }}#mh-60m-extras) shows a triangle where the FLIR is looking, once the camera is deployed.
