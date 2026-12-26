---
title: Primary Flight Display (PFD)
lead: The PFD shows attitude, airspeed, altitude, heading, torque and rotor speed on one page, with three compass modes.
keywords: [pfd, primary flight display, attitude, airspeed, altitude, radar altimeter, vertical speed, compass modes, hsi, arc, hover, stabilator]
seats: [PLT, CPLT]
---

Press `B1`{: .vab} (`PFD`{: .mpd}) on any MFD to open the Primary Flight Display. MFD 1 and MFD 4 show it when you enter the aircraft.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-90ec5926ad.png' | relative_url }}" alt="Primary Flight Display with its readings numbered 1 to 10">

The PFD shows feet, knots and nautical miles. Airspeed, altitude, ground speed, wind, torque and rotor speed come from the [HeliSim flight model]({{ '/flying/flight-model/' | relative_url }}).

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `B4`{: .vab} | `ARC`{: .mpd}, `HOVER`{: .mpd} or `HSI`{: .mpd} | Changes the [compass mode](#compass-modes). The label shows the mode that the next press selects. |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | The [page keys]({{ '/displays/mfd/' | relative_url }}#page-keys) |

`ALT`{: .mpd} and `IAS`{: .mpd} at the top of the page are not simulated. Set the selected altitude and airspeed on the flight director panel, see [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

## Indications

The numbers match the picture above.

| No. | Reading | What It Shows |
| --- | --- | --- |
| 1 | Stabilator position (STB) | The stabilator angle, from 0 to 40. |
| 2 | Airspeed (KTS) | A dial with a pointer and a number in the centre, in knots. The dial is marked up to 200 knots. |
| 3 | Ground speed (GS) and wind | Ground speed in knots. Below it are the wind speed in knots and an arrow that points the way the wind blows. |
| 4 | Attitude indicator | Pitch and roll against the horizon. The pitch ladder has a number every 10 degrees. Red chevrons mark steep nose-up and nose-down attitudes. |
| 5 | Barometric altitude (FEET) | A dial with a pointer and a number in the centre, in feet. The number moves in steps of 10 feet. |
| 6 | Vertical speed | A scale with a pointer. The number above the scale is the climb or descent rate in feet per minute. |
| 7 | Radar altimeter (RA) | Height above the ground in feet. The dial is hidden above about 1,000 feet. |
| 8 | Compass | Heading, with the current heading in the box above it. The compass has three modes, described below. |
| 9 | Fuel | Fuel bars and, below them, the total fuel on board in pounds. |
| 10 | Torque and rotor speed | `Q1`{: .mpd} and `Q2`{: .mpd} are the torque of each engine in percent. `NR`{: .mpd} is the rotor speed in percent. The two thin bars beside NR are the power turbine speeds of the engines (NP1 and NP2). |

### Bar Colours

The torque and speed bars change colour at the limits. The limits are the same as on the [EICAS Page]({{ '/displays/mfd/eicas/' | relative_url }}#bar-colours).

| Colour | Meaning |
| --- | --- |
| Green | Normal range |
| Yellow | Above the continuous limit, or outside the normal speed range |
| Red | Beyond the maximum |

### Flight Director Marks

The purple (magenta) marks show the values set on the flight director panel, see [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}):

- the mark on the airspeed dial is the selected airspeed (IAS),
- the mark on the altitude dial is the selected altitude (ALT), with its value above the dial,
- the mark on the radar altimeter dial is the selected radar altitude (RALT), with its value below the dial.

### Waypoint Information

The block to the right of the compass shows the selected waypoint:

| Line | Meaning |
| --- | --- |
| Name | The name of the selected waypoint |
| DTK | Desired track to the waypoint, in degrees |
| NM | Distance to the waypoint, in nautical miles |
| TTG | Time to go to the waypoint |

Change the selected waypoint on the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}) or on the [Flight Management System]({{ '/displays/fms/' | relative_url }}). See [Points and Routes]({{ '/mission/points/' | relative_url }}).

## Compass Modes

The `B4`{: .vab} key changes the compass mode. Its label shows the mode that the next press selects.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-7e44e86190.png' | relative_url }}" alt="The B4 key on the PFD, labelled ARC">

The modes follow each other in this order: HSI, ARC, HOVER, then HSI again. Each screen has its own mode.

### HSI

A full compass. A green needle points to the selected waypoint. This is the mode at start.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-158b32d9a8.png' | relative_url }}" alt="PFD compass in HSI mode">

### ARC

The upper part of the compass, drawn larger. The waypoints of the route are drawn as stars joined by lines, as on the Navigation Display.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-673992abd7.png' | relative_url }}" alt="PFD compass in ARC mode">

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-748e6360b3.png' | relative_url }}" alt="The same waypoint on the Navigation Display and on the PFD in ARC mode">

### HOVER

A full compass with two purple lines that cross. The lines move with the speed of the aircraft over the ground. They cross in the centre when the aircraft does not move.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-c8f128adf5.png' | relative_url }}" alt="PFD compass in HOVER mode">

The selected waypoint is a white star. The edge of the compass is 100 metres from the aircraft:

- the star stays at the edge while the waypoint is 100 metres away or more,
- the star moves towards the centre as you come closer,
- the star is in the centre when you are over the waypoint.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-7358e4eba0.png' | relative_url }}" alt="Waypoint star on the PFD compass in HOVER mode">
