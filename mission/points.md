---
title: Points and Routes
lead: "Where the aircraft's waypoints come from, how to add, select and delete them, and what the current waypoint drives."
keywords: [points, waypoints, route, waypoint list, FMS, NAV, TAC map, MicroDAGR, location stores, map mark, JVMF, direct to, auto-next, flight director]
seats: [PLT, CPLT]
---

## Description

The H-60 has one kind of point: the waypoint. It has no separate hazards, control measures or targets.

The aircraft does not keep a waypoint list of its own. The list you see is the waypoint list of **your group**, the same one the game uses for a group's orders.

- Crew members in the same group share one list and one current waypoint.
- A crew member in another group has a different list.
- The list stays with the group when you change aircraft.

One waypoint of the list is the **current waypoint**. Every navigation display points at it. See [Current Waypoint](#current-waypoint).

Waypoints are worked from two places: the NAV page of the [Flight Management System]({{ '/displays/fms/' | relative_url }}) and the cursor of the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}). This page uses the FMS key names from the FMS page: `L1`{: .vab} to `L5`{: .vab} on the left of the screen and `R1`{: .vab} to `R5`{: .vab} on the right, from top to bottom.

> Typing a grid on the FMS keypad, stored routes, a direct-to function and point types are not implemented yet in 0.8.0. To fly straight to a place, make a waypoint there and select it, or use a [Map Mark](#map-mark).
{: .note}

## Point Sources

| Source | How | Name of the New Waypoint |
|---|---|---|
| Mission | Waypoints the mission maker gave your group in the editor. See [For Mission Makers]({{ '/mission/editor/' | relative_url }}#waypoints). | The waypoint's description |
| TAC map | `CREATE WAYPT`{: .mpd} in the cursor's action menu. See [From the TAC Map](#from-the-tac-map). | Your name and a number |
| Location stores | `ADD TO WAYPOINTS`{: .mpd} on a stored location in the FMS. See [From the Location Stores](#from-the-location-stores). | The name of the place |
| FLIR | The **TDC Waypoint Set** keybind, or the waypoint key on the [FLIR page]({{ '/displays/mfd/flir/' | relative_url }}). See [From the FLIR](#from-the-flir). | A number, counting down from 99 |
| JVMF | `SET WAYPT`{: .mpd} on a position message on the [JVMF page]({{ '/displays/mfd/jvmf/' | relative_url }}). | Taken from the message |
| MicroDAGR | The MicroDAGR import in the FMS. It replaces the whole list. See [MicroDAGR Import](#microdagr-import). | The MicroDAGR names |
| Game map | <kbd>Shift</kbd> + click on the game map. This is a temporary mark and is not added to the list. See [Map Mark](#map-mark). | `MAP MARK`{: .mpd} |

A new waypoint goes to the end of the list. It does not become the current waypoint by itself.

Waypoints made on the TAC map, from the location stores, from the FLIR and from JVMF are also added to your ACE MicroDAGR.

## The NAV Page

Open the FMS menu and press `NAV`{: .mpd} (`R2`{: .vab}), or press the **NAV** key on the FMS keypad. The page has the title `NAVIGATION SYSTEM`{: .mpd}.

It shows the current waypoint:

- its name,
- its MGRS grid,
- the heading to it and the distance in nautical miles (`HDG`{: .mpd} and `NM`{: .mpd}),
- the time to reach it at your present ground speed (`TOF`{: .mpd}). It shows dashes when you are stopped or slow,
- its number in the list, for example 3/7.

| Key | Label | Action |
|---|---|---|
| `R1`{: .vab} | Next | Selects the next waypoint |
| `R2`{: .vab} | Previous | Selects the waypoint before |
| `R3`{: .vab} | `DEL`{: .mpd} | Deletes the current waypoint |
| `R4`{: .vab} | `LOCATION STORES`{: .mpd} | Opens the list of named places on the terrain |
| `R5`{: .vab} | `M-DAGR IMPORT`{: .mpd} | Opens the MicroDAGR import page |
| `L3`{: .vab} | `TGT`{: .mpd} | Points the FLIR at the current waypoint |
| `L4`{: .vab} | `SEND`{: .mpd} | Sends the current waypoint to everyone as a JVMF position message |
| `L5`{: .vab} | `MENU`{: .mpd} | Goes back to the FMS menu |

## Adding Waypoints

### From the TAC Map

1. Open the TAC page on an MFD.
2. Move the cursor to the place with the **Slew Cursor** keybinds.
3. Press **Cursor Select** to open the action menu.
4. Select `CREATE WAYPT`{: .mpd} and press **Cursor Select** again.
{: .steps}

The cursor and its keybinds are described on the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) page.

### From the Location Stores

The location stores list the named places of the terrain within 15 km of you, such as towns, hills and airports, in alphabetical order. The list is read when you open the page.

1. On the NAV page, press `LOCATION STORES`{: .mpd} (`R4`{: .vab}).
2. Change page with `R1`{: .vab} (page before) and `R2`{: .vab} (next page). Each page lists four places.
3. Press `L1`{: .vab}, `L2`{: .vab}, `L3`{: .vab} or `L4`{: .vab} to open the place on that line. The `STORED LOCATION`{: .mpd} page shows its name, its grid, and the heading and distance to it.
4. Press `ADD TO WAYPOINTS`{: .mpd} (`R4`{: .vab}).
{: .steps}

On the same page, `SLEW FLIR`{: .mpd} (`R3`{: .vab}) points the FLIR at the place without making a waypoint. `L5`{: .vab} goes back to the list.

A terrain without named places has an empty list.

### From the FLIR

1. Lock the FLIR on a point on the ground or on an object. See [FLIR]({{ '/targeting/flir/' | relative_url }}).
2. Press the **TDC Waypoint Set** keybind, or the waypoint key on the [FLIR page]({{ '/displays/mfd/flir/' | relative_url }}).
{: .steps}

Nothing happens if the FLIR is not locked on anything. Only a pilot who has control of the FLIR can do this.

### From a JVMF Message

Select a position message on the [JVMF page]({{ '/displays/mfd/jvmf/' | relative_url }}) and press `SET WAYPT`{: .mpd}. The first press adds the waypoint. A second press on the same message makes that waypoint the current waypoint.

With cTab loaded, cTab map markers arrive as JVMF messages, so they can become waypoints the same way. See [Compatibility]({{ '/mission/compatibility/' | relative_url }}#ctab).

### MicroDAGR Import {#microdagr-import}

The import copies the waypoints of your ACE MicroDAGR into the list.

1. On the NAV page, press `M-DAGR IMPORT`{: .mpd} (`R5`{: .vab}).
2. Press `L4`{: .vab} to set `WPT AUTO-NEXT`{: .mpd} to ON or OFF. See [Sequencing](#sequencing).
3. Press `ACCEPT`{: .mpd} (`R5`{: .vab}).
{: .steps}

> The import deletes every waypoint of your group first. This can break a single-player mission that uses group waypoints. The page shows the same warning.
{: .warning}

The import is not automatic. Do it again after you change the waypoints in the MicroDAGR. `L5`{: .vab} goes back without importing.

## Selecting and Deleting

- `R1`{: .vab} and `R2`{: .vab} on the NAV page step through the list. One step past either end of the list selects no waypoint: the page then shows 0 and the navigation cues have nothing to point at. Step once more to come back into the list.
- `DEL`{: .mpd} (`R3`{: .vab}) deletes the current waypoint. The waypoint before it becomes the current one. If the waypoint also exists in your MicroDAGR with the same name and position, it is deleted there too.
- The first waypoint of the list cannot be deleted.
- There is no key to move or rename a waypoint. Delete it and make a new one.

## Current Waypoint {#current-waypoint}

The current waypoint drives:

- the name, heading, distance and time on the FMS NAV page,
- the waypoint data on the [Primary Flight Display]({{ '/displays/mfd/pfd/' | relative_url }}) and the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}),
- the route on the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}),
- the waypoint cues on the [Helmet Display]({{ '/displays/hmd/' | relative_url }}),
- the NAV mode of the flight director. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

The flight director takes its waypoint from the crew member whose machine flies the aircraft. That is normally the pilot in the right seat. If the pilot and the copilot have different waypoints selected, NAV flies to the pilot's. NAV cannot be engaged with no waypoint, and it drops out if the waypoint goes away.

### On the TAC Map

- The current waypoint is drawn as a star.
- A line joins the current waypoint and the ones around it, up to six waypoints.
- Hold the cursor on a waypoint to read its grid, name, heading and distance.

### Sequencing {#sequencing}

The aircraft has no route sequencing of its own. What happens when you reach a waypoint depends on where the waypoint came from.

| Waypoint | On Arrival |
|---|---|
| Made on the TAC map, from the FLIR or from JVMF | Stays current until you select another |
| From the location stores or the MicroDAGR import, with `WPT AUTO-NEXT`{: .mpd} OFF | Stays current until you select another |
| From the location stores or the MicroDAGR import, with `WPT AUTO-NEXT`{: .mpd} ON | The game steps to the next waypoint when your group leader reaches it |
| From the mission | Follows the game's rules for that waypoint |

`WPT AUTO-NEXT`{: .mpd} is OFF until you turn it on, and it is your own setting.

> After you press `R1`{: .vab} or `R2`{: .vab}, your displays stay on the waypoint you picked, even if the game steps the group to the next one. Select the waypoint by hand from then on.
{: .note}

### Map Mark {#map-mark}

<kbd>Shift</kbd> + click on the game map sets the game's own custom mark. While it exists:

- it takes the place of the current waypoint on all of your displays, with the name `MAP MARK`{: .mpd},
- the flight director's NAV mode flies to it, if you are the pilot flying,
- the waypoint list is not changed.

Remove the mark on the game map to go back to the current waypoint of the list. This is the quickest way to fly straight to a place. The mark is yours alone: the rest of the crew does not see it.

## Using a Waypoint for the FLIR

| Control | Points the FLIR At |
|---|---|
| `TGT`{: .mpd} (`L3`{: .vab}) on the NAV page | The current waypoint |
| **TDC Slew Waypoint** keybind, or the waypoint slew key on the FLIR page | The current waypoint |
| `SLEW FLIR`{: .mpd} (`R3`{: .vab}) on a stored location | That place |
| `SLEW FLIR`{: .mpd} in the TAC map action menu | The point under the cursor |

None of these work while the other pilot has control of the FLIR. See [FLIR]({{ '/targeting/flir/' | relative_url }}).

## Sharing Waypoints

- `SEND`{: .mpd} (`L4`{: .vab}) on the NAV page sends the current waypoint as a JVMF position message to all recipients. The message carries the grid, the height and the waypoint's name. Another aircraft turns it into a waypoint with `SET WAYPT`{: .mpd}.
- Crew members in the same group already share the list.

## Keybinds

The keybinds are in the game's controls menu. None of them has a default key.

| Keybind | Category | Action |
|---|---|---|
| **Slew Cursor Up**, **Down**, **Left**, **Right** | H-60 Multi-Function Display | Moves the TAC map cursor |
| **Cursor Select** | H-60 Multi-Function Display | Opens the action menu, and picks an item in it |
| **TDC Waypoint Set** | H-60 FLIR | Makes a waypoint where the FLIR is locked |
| **TDC Slew Waypoint** | H-60 FLIR | Points the FLIR at the current waypoint |

See the [Keybind Reference]({{ '/reference/keybinds/' | relative_url }}) for the full list.
