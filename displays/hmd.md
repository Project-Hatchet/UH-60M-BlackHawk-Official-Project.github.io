---
title: Helmet Display (HMD)
lead: The helmet display puts flight symbology in front of your eye, by day and with night vision goggles, with extra cues on the MH-60M.
keywords: [hmd, hud, helmet display, an/avs-7, hud-24t, symbology, imperial, metric, brightness, night vision, nvg, velocity vector, flir cue, hmd default mode]
seats: [PLT, CPLT]
---

## Description

The helmet display (HMD) puts flight data in front of your eye, so you can fly with your head up. Since 0.8.0 every variant uses the same display. The MH-60M and the MH-60M DAP add cues for waypoints, the FLIR and weapons.

The pilot and the copilot each have their own display. Other crew do not have one.

## Turning It On

The display is controlled from the HUD page of your [Flight Management System]({{ '/displays/fms/' | relative_url }}#hud).

1. On the FMS menu, press `MSN SYS`{: .mpd}.
2. Press `HUD`{: .mpd}.
3. Press `IMPERIAL ON`{: .mpd} or `METRIC ON`{: .mpd}.
{: .steps}

| FMS Key | Function |
| --- | --- |
| `OFF`{: .mpd} | Turns the display off |
| `IMPERIAL ON`{: .mpd} | Turns it on with feet, knots and nautical miles |
| `METRIC ON`{: .mpd} | Turns it on with metres and kilometres |
| `BRT`{: .mpd} | Makes it brighter |
| `DIM`{: .mpd} | Makes it dimmer |

`BRT`{: .mpd} and `DIM`{: .mpd} change the brightness by 10 % for each press, and by 5 % below 30 %.

The mode is your own. It does not change the display of the other pilot. The display has no keybind. To have it on when you take a pilot seat, set **HMD Default Mode** in the [settings](#settings).

## Modes

| Mode | Shows |
| --- | --- |
| Off | Nothing |
| Imperial | The symbology with feet, knots and nautical miles |
| Metric | The symbology with metres, metres per second and kilometres |

| Value | Imperial | Metric |
| --- | --- | --- |
| Altitude | Feet | Metres |
| Distance to the waypoint | Nautical miles | Kilometres |
| Ground speed | Knots | Metres per second |

> The hover page and the decluttered modes of older versions are gone. The display has one symbology format in 0.8.0.
{: .note}

## By Day and With Night Vision

- With night vision goggles on, the symbology shows in the goggles.
- Without goggles, the symbology shows in a small eyepiece in front of one eye.
- The display is hidden while you are in the fullscreen FLIR view.

Night vision goggles are described in [Night Vision]({{ '/targeting/nvs/' | relative_url }}).

## Symbology

<img src="{{ '/images/uh60m/guides-heads-up-display-1484628554.png' | relative_url }}" alt="Helmet display with each symbol labelled">

| Symbol | Where | Meaning |
| --- | --- | --- |
| Heading tape | Top centre | Aircraft heading, with a number every 30 degrees. A caret shows the bearing to the current waypoint. |
| Roll scale | Under the heading tape | Marks at 0, 10, 20 and 30 degrees each side, with a pointer |
| Aircraft reference and pitch ladder | Centre | The horizon line and pitch lines at 10, 20 and 30 degrees up and down |
| Velocity vector | Centre | The direction and speed of the aircraft over the ground |
| Ground speed | Top left, marked `G`{: .mpd} | Speed over the ground |
| Torque | Left, marked `Q1`{: .mpd} and `Q2`{: .mpd} | Torque of engine 1 and engine 2 |
| Turbine gas temperature | Left, marked `T1`{: .mpd} and `T2`{: .mpd} | TGT of engine 1 and engine 2 |
| Barometric altitude | Top right, marked `B`{: .mpd} | Altitude above sea level |
| Radar altitude | Right, number and bar | Height above the ground. The bar covers 0 to 200 ft. |
| Vertical speed | Right, caret on the scale | Rate of climb or descent |
| Trim ball | Bottom centre | Shows a slip or a skid |
| Waypoint block | Bottom right | Bearing to the current waypoint, distance, time to go and the clock |

The current waypoint is the one selected on the navigation page of the [Flight Management System]({{ '/displays/fms/' | relative_url }}#navigation). See [Points and Routes]({{ '/mission/points/' | relative_url }}).

## MH-60M Extras

The MH-60M and the MH-60M DAP show these cues as well.

| Symbol | Meaning |
| --- | --- |
| Home plate | Sits on the current waypoint in the outside world |
| Waypoint name | Above the waypoint block |
| FLIR triangle | Shows where the FLIR camera is looking. It shows once the FLIR is deployed. |
| Four ticks around the triangle | The laser designator is on |
| Weapon name and rounds | On the left side, for the selected weapon |
| Circle | Gun selected: the point the rounds will hit |
| Cross | Rockets selected: the point the rockets will hit |
| Corner brackets | Missile selected: aiming mark ahead of the aircraft |

See [FLIR]({{ '/targeting/flir/' | relative_url }}) for the camera, [Laser]({{ '/targeting/laser/' | relative_url }}) for the designator and [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}) for the weapons.

## What Changed in 0.8.0

- The separate MH-60M display is gone. Every variant uses the display on this page.
- The hover page, the airport corner markers and the decluttered modes are gone.
- The FMS has one HUD page for every variant.

## Settings

The settings are in the addon options, under **Hatchet H-60 > HMD**. See [Addon Settings]({{ '/getting-started/settings/' | relative_url }}).

| Setting | Values | What It Does |
| --- | --- | --- |
| **HMD Default Mode** | Off, Imperial, Metric | The mode the display starts in when you take a pilot seat. The default is Off. |
| **Color** | Colour picker | The colour of the symbology. The default is green. |
| **Brightness (%)** | Percent | The brightness of the symbology. The default is 60 %. |
