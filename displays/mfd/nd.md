---
title: Navigation Display (ND)
lead: The ND shows a compass with the route, hover symbols and threat warning symbols around the aircraft.
keywords: [nd, navigation display, waypoints, route, cmws, threat warning, hover symbology, radar altimeter, display mode, declutter]
seats: [PLT, CPLT]
---

Press `B2`{: .vab} (`ND`{: .mpd}) on any MFD to open the Navigation Display.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-primary-flight-display-748e6360b3.png' | relative_url }}" alt="Navigation Display on the left screen, in ALL mode with hover symbols and a waypoint">

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `T2`{: .vab} | `DISPLAY`{: .mpd} | Changes the [display mode](#display-modes) |
| `R3`{: .vab} | Up arrow | Next waypoint |
| `R4`{: .vab} | Down arrow | Previous waypoint |
| `R3`{: .vab} | `CNCL`{: .mpd} | With the CAS window open: closes the window |
| `B4`{: .vab} | `IVHMS`{: .mpd} | Opens the [IVHMS Page]({{ '/displays/mfd/ivhms/' | relative_url }}) |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | The [page keys]({{ '/displays/mfd/' | relative_url }}#page-keys) |

## Indications

| Item | Where | What It Shows |
| --- | --- | --- |
| Compass | Centre | A full compass with the aircraft in the middle. The current heading is in the box at the top. |
| Ground speed and wind | Top left | Ground speed (`GS`{: .mpd}) in knots. Below it are the wind speed in knots and an arrow that points the way the wind blows. |
| `DISPLAY`{: .mpd} | Top | The display mode that is selected (see below) |
| Radar altimeter (`RA`{: .mpd}) | Top right | Height above the ground in feet. The dial is hidden above about 1,000 feet. |
| Waypoint block | Right | The name of the selected waypoint, the desired track (`DTK`{: .mpd}), the distance in nautical miles (`NM`{: .mpd}) and the time to go (`TTG`{: .mpd}) |

Ground speed, wind and radar altitude come from the [HeliSim flight model]({{ '/flying/flight-model/' | relative_url }}).

### Flight Director Marks

The purple (magenta) marks show values set on the flight director panel, see [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}):

- the mark on the compass is the selected heading (HDG),
- the mark on the radar altimeter dial is the selected radar altitude (RALT), with its value below the dial.

## Waypoints

The ND and the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) share the same waypoints. Creating and managing them is described in [Points and Routes]({{ '/mission/points/' | relative_url }}).

- A green pointer on the compass shows the direction to the selected waypoint.
- The route is drawn as stars joined by lines. The first leg is purple and the later legs are white. Up to six waypoints are drawn.
- The position from a JVMF message is drawn as a blue square with a label.

`R3`{: .vab} selects the next waypoint and `R4`{: .vab} the previous one. Arrows on the screen mark the two keys.

> The route is drawn only while the TAC map is centred on the aircraft. If it is not, the ND shows `ALIGN TAC TO SELF TO SEE WAYPOINTS`{: .mpd}.
{: .note}

## Display Modes

Press `T2`{: .vab} (`DISPLAY`{: .mpd}) to change the display mode. The modes follow each other in this order:

| Mode | Shows |
| --- | --- |
| `ALL`{: .mpd} | The route, the threat symbols and, at low speed, the hover symbols |
| `NAV`{: .mpd} | The route only |
| `CMWS`{: .mpd} | The threat symbols only |
| `HOVER`{: .mpd} | The hover symbols all the time |

The compass, the waypoint pointer and the waypoint block show in every mode. Each screen has its own mode.

## Hover Symbols

The hover symbols are blue:

- a line from the aircraft with a small diamond at its end, which shows the direction and speed of the aircraft over the ground,
- the selected waypoint with its distance in feet,
- the word `HOVER`{: .mpd} at the bottom of the page.

In ALL mode the hover symbols show while the ground speed is below about 20 knots and the aircraft is off the ground. In HOVER mode they show all the time.

## Threat Symbols (CMWS)

In the ALL and CMWS modes the ND shows threats around the aircraft out to 4 km.

| Symbol | Meaning |
| --- | --- |
| White square with a triangle inside | A radar that is switched on |
| The same symbol in blue | A friendly radar |
| The symbol on a yellow background | A radar that tracks your aircraft |
| The symbol on a red background | A radar that is locked on your aircraft |
| Red square with a red **M** | A missile in flight |

When the missile warning sensors are damaged, the ND shows `CMWS FAIL`{: .mpd} in place of the symbols and the EICAS shows the `CMWS FAIL`{: .mpd} caution. Countermeasures are described in [Survivability]({{ '/weapons/ase/' | relative_url }}).

## CAS Window

When a new caution or advisory comes, a CAS window opens in the lower right corner of the ND. It lists the first six messages of the EICAS boxes: cautions at the top, then advisories.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-bec05947b8.png' | relative_url }}" alt="CAS window in the lower right corner of the TAC and ND pages">

Press `R3`{: .vab} (`CNCL`{: .mpd}) to close the window. While the window is open, the waypoint keys `R3`{: .vab} and `R4`{: .vab} do not change the waypoint. Close the window first.

See [CAS Window on the ND and TAC Pages]({{ '/displays/mfd/eicas/' | relative_url }}#cas-window) for details.
