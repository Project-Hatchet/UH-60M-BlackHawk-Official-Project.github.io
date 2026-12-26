---
title: FLIR
lead: "Operating the FLIR turret camera from the pilot and copilot seats: deploying it, slewing, zoom and vision modes, the three camera states, and who has control."
keywords: [flir, camera, turret, slew, zoom, vision mode, dtv, whot, bhot, geo lock, gnd stab, pnt trk, follow, track, copilot camera, tdc, fullscreen, deadzone]
seats: [PLT, CPLT]
---

The Forward Looking InfraRed camera (FLIR) is a turret camera under the nose. It is the aircraft's only targeting sensor, and the laser designator is part of it (see [Laser]({{ '/targeting/laser/' | relative_url }})). Only the pilot and the copilot can use it.

This page covers operating the camera. The layout of the FLIR page on the MFD, its tapes, status boxes and bezel keys are described in [FLIR Page]({{ '/displays/mfd/flir/' | relative_url }}).

## Aircraft With a FLIR

| Aircraft | FLIR Camera |
| --- | --- |
| MH-60M, MH-60M DAP | Yes |
| HH-60G/M Pavehawk | Yes |
| UH-60M, UH-60M Slick, HH-60M MEDEVAC, S-70i | No |

## FLIR Video

The camera picture is displayed in three places.

| Where | Seat | How to Open It |
| --- | --- | --- |
| On an MFD | Pilot, copilot | Select the `TAC`{: .mpd} page, then press `FLIR`{: .mpd}. See [FLIR Page]({{ '/displays/mfd/flir/' | relative_url }}). |
| Fullscreen | Pilot | The base game's pilot camera view |
| Fullscreen | Copilot | The **Copilot Camera** keybind. Press it again to close the view. |

The same picture shows on every MFD that is on the FLIR page. The picture keeps its proportions on any monitor, including ultrawide.

The copilot's fullscreen view also shows the camera direction, zoom, vision mode, your grid, ground speed in knots, radar altitude in feet, the grid and range of the point under the crosshair, the time, `GEOLOCK`{: .mpd} when the camera is locked and `LRF ARMED`{: .mpd} when the laser is on.

When the copilot opens the map from the fullscreen view, the view closes. It opens again when the map is closed.

The helmet display is hidden while you are in the fullscreen view.

## Deploying the Camera {#deploy}

The camera starts stowed. The FLIR page reads `FLIR STOWED`{: .mpd} and `PRESS DEPLOY TO PREPARE FLIR PAYLOAD`{: .mpd}.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-030d0cb3ad.png' | relative_url }}" alt="FLIR page with the camera stowed and the DEPLOY FLIR key at T1">

1. Open the FLIR page on one of your MFDs.
2. Press `T1`{: .vab} `DEPLOY FLIR`{: .mpd}.
3. Wait for the countdown. The page reads `PREPARING PAYLOAD`{: .mpd} with the seconds left. It takes 20 seconds.
4. The MFD changes to the main FLIR page when the camera is ready.
{: .steps}

Either pilot can deploy the camera.

> If you open the fullscreen view while the camera is stowed, the picture is dark and a hint tells you the payload is stowed. Deploy the camera from the MFD first.
{: .note}

## Slewing

| Where You Are | How to Slew |
| --- | --- |
| Cockpit view, with a FLIR page on one of your MFDs | The **FLIR Slew Up**, **Down**, **Left** and **Right** keybinds, or **FLIR Slew Aim** and the mouse |
| Pilot fullscreen | Mouse |
| Copilot fullscreen | Mouse |

Press **FLIR Slew Aim** once to move the camera with the mouse. Press it again to give the mouse back. It works only from the cockpit view, with a FLIR page on one of your MFDs.

- The camera turns all the way round. It looks up to 40 degrees above the horizon and straight down.
- The slew speed gets slower as you zoom in.

## Zoom

There are five zoom steps, from wide to narrow. The zoom does not move smoothly between them.

| Where You Are | How to Zoom |
| --- | --- |
| Cockpit view | **FLIR Zoom In**, **FLIR Zoom Out** keybinds |
| Pilot fullscreen | Base game zoom keys |
| Copilot fullscreen | Base game zoom keys, or **FLIR Zoom In**, **FLIR Zoom Out** |

## Vision Modes

The camera has four modes. The copilot's fullscreen view shows the name of the mode.

| Mode | Name on Screen |
| --- | --- |
| Daylight TV | `DTV`{: .mpd} |
| Night Vision | `NVG`{: .mpd} |
| Thermal, White Hot | `WHOT`{: .mpd} |
| Thermal, Black Hot | `BHOT`{: .mpd} |

Change the mode with the base game's vision mode key. From the cockpit view, with the picture on an MFD, it is the vision mode key for vehicle passengers.

The selected mode is shared between the two pilots. The fullscreen view opens in the mode that is selected.

## Camera States {#states}

The camera is always in one of three states.

| State | What the Camera Does | Shown As |
| --- | --- | --- |
| Free | Points where you slew it | No status box |
| Geo-Locked | Holds one point on the ground | `GND STAB`{: .mpd} on the MFD, `GEOLOCK`{: .mpd} in the copilot's fullscreen view |
| Following a Target | Follows a vehicle or a person | `GND STAB`{: .mpd} and `PNT TRK`{: .mpd} on the MFD |

### The Lock Key {#lock}

The lock key is the base game's turret stabilisation control (default <kbd>Ctrl</kbd>+<kbd>T</kbd>). The mod adds no key of its own for it. It works from the cockpit view and from both fullscreen views. Each press does one thing:

| Camera State | Crosshair Is On | Result |
| --- | --- | --- |
| Free | A vehicle or a person | Following that target |
| Free | The ground or a building | Geo-locked on that point |
| Free | Open sky | Nothing |
| Geo-Locked | A vehicle or a person | Following that target |
| Geo-Locked | Anything else | Free |
| Following a Target | Anything | Free |

The lock looks up to 16 km along the line of sight.

A moving vehicle is easy to miss by a little. If the crosshair is close to a vehicle, the lock still takes it. This works only for a vehicle that is near the aim line, in front of what the crosshair touches, and in line of sight. The window gets smaller as you zoom in. A vehicle far off, behind a hill or behind a building is not taken. An aircraft against open sky can be locked the same way, out to 5 km.

### Slewing While Locked {#slew-locked}

You do not have to unlock the camera to move it.

| Camera State | When You Slew |
| --- | --- |
| Free | The camera moves |
| Geo-Locked | The lock point moves with your slew and stays locked where you leave it |
| Following a Target | The camera stops following and becomes geo-locked at the target's position. Keep slewing to move the point. |

A very small mouse movement does not break a follow. Set how much movement is needed with the **FLIR Slew Deadzone** setting.

### Other Ways to Lock

All of these geo-lock the camera on a point:

- `R5`{: .vab} `SLEW WAYPT`{: .mpd} on the FLIR page, or the **TDC Slew Waypoint** keybind: the current waypoint.
- `SLEW FLIR`{: .mpd} in the TAC map action menu: the map cursor. See [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}).
- `TGT`{: .mpd} on the FMS navigation page: the current waypoint. `SLEW FLIR`{: .mpd} on an FMS location page: that location. See [Flight Management System]({{ '/displays/fms/' | relative_url }}).
- The laser spot tracker, when it finds a laser spot. See [Laser]({{ '/targeting/laser/' | relative_url }}#lst).

### Marking a Waypoint

1. Lock the camera on a point or a target.
2. Press `R6`{: .vab} `CREATE WAYPT`{: .mpd} on the FLIR page, or the **TDC Waypoint Set** keybind.
{: .steps}

The waypoint is added to the FMS waypoint list and to your MicroDAGR. The first one is named `99`{: .mpd}, the next `98`{: .mpd}, and so on. Nothing happens if the camera is not locked. See [Points and Routes]({{ '/mission/points/' | relative_url }}).

### Range and Grid of the Lock Point {#range}

While the camera is locked, the text line under the top tape of the FLIR page shows the range to the lock point in metres and its MGRS grid. If the lock point is within 30 m of a waypoint, the waypoint name follows.

## In Multiplayer {#control}

The two pilots cannot slew the camera at the same time.

- The first pilot to open the fullscreen view has control.
- The other pilot can still open the fullscreen view and watch. They cannot slew, lock, or send the camera to a waypoint. A hint says which pilot has control.
- If both open it at the same moment, the pilot keeps control.
- Control ends when you leave the fullscreen view.
- When nobody is in the fullscreen view, either pilot can slew from the cockpit.

| Action | Pilot | Copilot | Other Crew |
| --- | --- | --- | --- |
| See the picture on an MFD | Yes | Yes | No |
| Deploy the camera | Yes | Yes | No |
| Slew, zoom, lock, change vision mode | Yes | Yes | No |
| Fullscreen | Base game pilot camera view | **Copilot Camera** keybind | No |
| Fire the laser designator | Yes | Yes | No |
| Change weapons and fire from the fullscreen view | No | Yes, with the base game next weapon and fire controls | No |

The copilot's weapons are the pylons assigned to the copilot. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}#station-control).

## Helmet Display Cue

On the MH-60M and the MH-60M DAP, the helmet display shows a triangle where the FLIR is looking, once the camera is deployed. Four ticks around the triangle mean the laser designator is on. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).

## Keybinds

The FLIR keybinds are in the game's own controls menu, under **Controls > H-60 FLIR**. None of them has a default key.

| Keybind | Action |
| --- | --- |
| **FLIR Zoom In** | One zoom step in |
| **FLIR Zoom Out** | One zoom step out |
| **FLIR Slew Aim** | Starts or stops slewing with the mouse from the cockpit |
| **FLIR Slew Up** | Slews up while held |
| **FLIR Slew Down** | Slews down while held |
| **FLIR Slew Left** | Slews left while held |
| **FLIR Slew Right** | Slews right while held |
| **TDC Waypoint Set** | Makes a waypoint at the lock point |
| **TDC Slew Waypoint** | Locks the camera on the current waypoint |
| **Copilot Camera** | Copilot: opens or closes the fullscreen view |

The laser keybinds **Fire Laser [TOGGLE]** and **Fire Laser [HOLD]** are under **Controls > H-60 Weapons**. The full list of keybinds is in [Keybinds]({{ '/reference/keybinds/' | relative_url }}).

> In older versions, the copilot camera keybind was under Configure Addons. It moved in 0.8.0. Bind it again under Controls > H-60 FLIR.
{: .note}

## Settings

The settings are in the addon options, under **Hatchet H-60 > FLIR**. See also [Settings]({{ '/getting-started/settings/' | relative_url }}).

| Setting | What It Does |
| --- | --- |
| FLIR Aim Slew Block Mouse | Stops the mouse from moving the cyclic while you slew with **FLIR Slew Aim** |
| FLIR Aim Slew Speed | Slew speed with the mouse |
| FLIR Aim Slew Pan Speed | Left and right speed with the mouse, compared with up and down |
| FLIR Key Slew Speed | Slew speed with the slew keybinds |
| FLIR Key Slew Pan Speed | Left and right speed with the slew keybinds, compared with up and down |
| FLIR Slew Deadzone | How much mouse movement counts as a slew |
| Animate Turret | Turns the FLIR turret on the aircraft model with the camera |
| Sync Delay | Time between camera updates sent to the other pilot |

Animate Turret and Sync Delay are the same for every player on a server.
