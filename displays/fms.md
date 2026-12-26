---
title: Flight Management System (FMS)
lead: The FMS unit on the centre console, its keys and its pages for checklists, navigation, fuel data, mission systems, the helmet display and radios.
keywords: [fms, flight management system, cdu, keypad, line select keys, checklists, navigation, waypoints, microdagr, location stores, fuel, refuelling probe, hud page, radios, acre]
seats: [PLT, CPLT]
---

The Flight Management System (FMS) is the small screen with a keypad on the centre console. There are two: the pilot uses the right one and the copilot uses the left one. This page describes the unit and its pages. Creating and flying waypoints and routes is described in [Points and Routes]({{ '/mission/points/' | relative_url }}).

## The Unit

Each FMS has five line keys on the left side of the screen and five on the right side. This page calls them `L1`{: .vab} to `L5`{: .vab} and `R1`{: .vab} to `R5`{: .vab}, from top to bottom. The label of a key is drawn on the screen beside it. A `<`{: .mpd} or `>`{: .mpd} in a label points to the key.

Press a key the same way as any cockpit button: look at it and press **Interact** (default <kbd>F</kbd>), or click it with the cockpit mouse cursor. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).

- The FMS is always on. It does not need electrical power.
- The top line of every page shows the time.
- When you change the page of your FMS, the rest of the crew sees the same page on that FMS.

### Keypad

Three keys of the keypad open a page from anywhere:

| Keypad Key | Opens |
| --- | --- |
| `MSN`{: .vab} | [Mission Systems](#mission-systems) |
| `NAV`{: .vab} | [Navigation](#navigation) |
| `CLC`{: .vab} | [Fuel](#fuel) |

`SPC`{: .vab}, `CLR`{: .vab}, `EGI`{: .vab}, `FPN`{: .vab}, `DAT`{: .vab}, `<`{: .vab}, `>`{: .vab} and `ENT`{: .vab} are not simulated.

> The real unit takes typed entries through a scratchpad line, for example a grid or a frequency. Typed keyboard entry is not implemented yet in 0.8.0. The letter and number keys do nothing, and every function is on a line key.
{: .note}

## Menu

The FMS shows the `MENU`{: .mpd} page at start.

| Key | Label | Opens |
| --- | --- | --- |
| `R1`{: .vab} | `CHECKLISTS`{: .mpd} | [Checklists](#checklists) |
| `R2`{: .vab} | `NAV`{: .mpd} | [Navigation](#navigation) |
| `R3`{: .vab} | `FUEL`{: .mpd} | [Fuel](#fuel) |
| `R4`{: .vab} | `MSN SYS`{: .mpd} | [Mission Systems](#mission-systems) |
| `L1`{: .vab} | `COM`{: .mpd} | [Radios](#radios). Works only with ACRE loaded. |

## Checklists

| Key | Label | Function |
| --- | --- | --- |
| `L1`{: .vab} | `STARTUP`{: .mpd} | Opens the start-up checklist |
| `L2`{: .vab} | `SHUTDOWN`{: .mpd} | Opens the shutdown checklist |
| `L5`{: .vab} | `MENU`{: .mpd} | Goes back to the menu |

Each checklist has two pages. Press `R5`{: .vab} to go to the second page (`ENGINE START >`{: .mpd} or `POWER DOWN >`{: .mpd}). `L5`{: .vab} goes back one page.

While a checklist page is open, numbered green and red labels show on the cockpit switches of that page. The numbers match the steps of the checklist.

The full procedures are in [Start-Up]({{ '/flying/startup/' | relative_url }}) and [Shutdown]({{ '/flying/shutdown/' | relative_url }}).

## Navigation

The `NAVIGATION SYSTEM`{: .mpd} page shows the current waypoint: its name, its MGRS grid, the heading and distance in nautical miles, and its number in the list.

The waypoints are the waypoints of your group. The current waypoint is the one shown on the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}), the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) and the [helmet display]({{ '/displays/hmd/' | relative_url }}).

| Key | Label | Function |
| --- | --- | --- |
| `R1`{: .vab} | Up arrow | Selects the next waypoint |
| `R2`{: .vab} | Down arrow | Selects the waypoint before |
| `R3`{: .vab} | `DEL`{: .mpd} | Deletes the current waypoint. The first waypoint in the list cannot be deleted. |
| `R4`{: .vab} | `LOCATION STORES >`{: .mpd} | Opens the list of places on the terrain |
| `R5`{: .vab} | `M-DAGR IMPORT >`{: .mpd} | Opens the MicroDAGR import page |
| `L3`{: .vab} | `TGT`{: .mpd} | Locks the FLIR camera on the current waypoint. See [FLIR]({{ '/targeting/flir/' | relative_url }}). |
| `L4`{: .vab} | `SEND`{: .mpd} | Sends the current waypoint as a [JVMF]({{ '/displays/mfd/jvmf/' | relative_url }}) position message |
| `L5`{: .vab} | `< MENU`{: .mpd} | Goes back to the menu |

Every way to add a waypoint is listed in [Points and Routes]({{ '/mission/points/' | relative_url }}).

### MicroDAGR Import

This page copies the waypoints of your ACE MicroDAGR into the FMS.

| Key | Label | Function |
| --- | --- | --- |
| `L4`{: .vab} | `WPT AUTO-NEXT`{: .mpd} | Sets the option to ON or OFF |
| `R5`{: .vab} | `ACCEPT >`{: .mpd} | Imports the waypoints and goes back to the navigation page |
| `L5`{: .vab} | `< NAV`{: .mpd} | Goes back without importing |

> The import replaces the waypoints of your group. This can break single-player missions that use waypoints. The page shows the same warning.
{: .warning}

The import is not automatic. Do it again after you change the waypoints in the MicroDAGR.

### Location Stores

The location stores list the named places of the terrain within 15 km of the aircraft. Each page lists four places.

| Key | Function |
| --- | --- |
| `R1`{: .vab} | Page before |
| `R2`{: .vab} | Next page |
| `L1`{: .vab}–`L4`{: .vab} | Opens the place on that line |
| `L5`{: .vab} | Goes back to the navigation page |

The `STORED LOCATION`{: .mpd} page shows the name, the grid, the heading and the distance of the place.

| Key | Label | Function |
| --- | --- | --- |
| `R3`{: .vab} | `SLEW FLIR >`{: .mpd} | Locks the FLIR camera on the place |
| `R4`{: .vab} | `ADD TO WAYPOINTS >`{: .mpd} | Adds the place to the waypoint list and to your MicroDAGR |
| `L5`{: .vab} | `< LOCATIONS`{: .mpd} | Goes back to the list |

## Fuel

The fuel page has the title `PERFORMANCE DATA`{: .mpd}.

| Line | Meaning |
| --- | --- |
| `FUEL QTY`{: .mpd} | Fuel on board, in pounds |
| `FUEL CONSUMPTION`{: .mpd} | Fuel flow, in pounds per minute |
| `TIME REMAINING`{: .mpd} | Flight time left at this fuel flow |
| `RANGE`{: .mpd} | Distance left, in nautical miles |
| `PROBE`{: .mpd} | State of the refuelling probe: `NOT INSTALLED`{: .mpd}, `RETRACTED`{: .mpd}, `MOVING`{: .mpd} or `EXTENDED`{: .mpd} |

| Key | Label | Function |
| --- | --- | --- |
| `R1`{: .vab} | | On aircraft with a refuelling probe: extends or retracts it. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}). |
| `L5`{: .vab} | `< MENU`{: .mpd} | Goes back to the menu |

The fuel system is described in [Fuel System]({{ '/aircraft/fuel/' | relative_url }}).

## Mission Systems

| Key | Label | Opens |
| --- | --- | --- |
| `L1`{: .vab} | `< WEAPONS`{: .mpd} | Weapon systems page |
| `L2`{: .vab} | `< RADAR`{: .mpd} | Radar page |
| `L3`{: .vab} | `< HUD`{: .mpd} | Helmet display page |
| `L5`{: .vab} | `< MENU`{: .mpd} | Menu |

`ASE >`{: .mpd} and `FLIR >`{: .mpd} are not simulated.

### Weapon Systems

The `WEAPON SYSTEMS`{: .mpd} page lists the weapon on each pylon with its rounds, and the countermeasures.

| Key | Label | Function |
| --- | --- | --- |
| `R5`{: .vab} | `MASTER ARM`{: .mpd} | Arms or safes the weapons |
| `L5`{: .vab} | `MENU`{: .mpd} | Goes back to mission systems |

See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).

### Radar

The `AN/APQ-187 RADAR`{: .mpd} page shows `STATUS`{: .mpd} as `ACTIVE`{: .mpd} while the aircraft's radar is switched on and `STBY`{: .mpd} while it is off. It has no keys of its own. `L5`{: .vab} goes back to mission systems.

`AUTO RECOVER`{: .mpd} and `TERRAIN FOLLOW HUD`{: .mpd} are not simulated.

### HUD

The page has the title `AN/AVS-7 HUD`{: .mpd}. It controls your own [helmet display]({{ '/displays/hmd/' | relative_url }}).

| Key | Label | Function |
| --- | --- | --- |
| `L1`{: .vab} | `OFF`{: .mpd} | Turns the helmet display off |
| `L2`{: .vab} | `IMPERIAL ON`{: .mpd} | Turns it on with feet, knots and nautical miles |
| `R2`{: .vab} | `METRIC ON`{: .mpd} | Turns it on with metric units |
| `R4`{: .vab} | `BRT`{: .mpd} | Makes it brighter |
| `L4`{: .vab} | `DIM`{: .mpd} | Makes it dimmer |
| `L5`{: .vab} | `< MSN SYS`{: .mpd} | Goes back to mission systems |

`BRT`{: .mpd} and `DIM`{: .mpd} change the brightness by 10 % for each press, and by 5 % below 30 %.

## Radios

The `COMMUNICATIONS`{: .mpd} page needs ACRE. Without ACRE the `COM`{: .mpd} key does nothing.

The page lists four radios: `FM1`{: .mpd}, `UHF`{: .mpd}, `VHF`{: .mpd} and `FM2`{: .mpd}. Press `L1`{: .vab} to `L4`{: .vab} to open the settings of a radio.

| Key | Function |
| --- | --- |
| `R1`{: .vab} | Opens the list of presets. On the list, `R1`{: .vab} and `R2`{: .vab} change page and `L1`{: .vab} to `L4`{: .vab} set the radio to the preset on that line. |
| `R5`{: .vab} | Turns the radio on or off |
| `L1`{: .vab}, `L2`{: .vab} | Channel up, channel down |
| `L3`{: .vab}, `L4`{: .vab} | Changes the ear the radio plays in |
| `L5`{: .vab} | Goes back |

See [Compatibility]({{ '/mission/compatibility/' | relative_url }}) for ACRE.
