---
title: Compatibility
lead: "The mods the H-60 needs, the mods it works with, old vtx names and multiplayer notes."
keywords: [compatibility, requirements, dependencies, CBA, ACE, Hatchet Framework, HeliSim, ACRE, cTab, USAF, Reaction Forces, TFAR, vtx, hct, aliases, multiplayer, server, mods]
---

## Required Mods

The Hatchet H-60 0.8.0 needs the latest versions of these four mods. Load all of them together with the H-60. The aircraft does not work without them.

| Mod | What the H-60 Uses It For |
|---|---|
| [CBA A3](https://steamcommunity.com/sharedfiles/filedetails/?id=450814997) | The settings system and the mod's event handling |
| [ACE3](https://steamcommunity.com/sharedfiles/filedetails/?id=463939057) | See [ACE3](#ace3) below |
| [Hatchet Framework](https://steamcommunity.com/sharedfiles/filedetails/?id=2941986336) | The clickable cockpit and the scripts that run while you are in a seat |
| [BradMick's HeliSim](https://steamcommunity.com/sharedfiles/filedetails/?id=3806917476) | Version 1.6.1 or later. The flight model, the engines, and the electrical, hydraulic and fuel systems |

Installing is described on the [Installation]({{ '/getting-started/installation/' | relative_url }}) page.

### ACE3 {#ace3}

ACE is not optional. The H-60 is built on these parts of it:

| ACE Feature | Use in the H-60 |
|---|---|
| Interaction menu | Cabin doors, hoist, hoist operator, parts, cargo loading, stretcher, boat |
| Hellfire, missile guidance and laser | The AGM-114 missiles, the APKWS rocket, laser codes and the laser spot tracker |
| Pylons | Changing the MH-60M DAP's loadout in the field, and the pylon position interaction |
| Fast roping | The FRIES bar and the fast rope points in the cabin |
| Dragging and cargo | Carrying removed parts and stretchers, and loading parts as cargo |
| MicroDAGR | Waypoints made in the aircraft are copied to your MicroDAGR, and the FMS can import from it |
| Medical | The cabin's patient seats for treatment in the aircraft. With ACE Medical loaded, the Hydra rockets' scripted warhead damage is applied through it. |

### HeliSim {#helisim}

The H-60 has no other flight model. The game's Standard and Advanced flight models are not used, and the older H-60 flight models are gone. See [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}).

## Optional Mods

The support for these mods is built in. Each part switches on when its mod is loaded and does nothing otherwise. Nothing extra needs to be installed.

### ACRE2 {#acre2}

With ACRE2 loaded, every aircraft has an intercom and four radio racks.

| Rack | Name in ACRE | Radio |
|---|---|---|
| 1 | Comm 1 - AN/ARC-201 | AN/PRC-117F, fixed |
| 2 | Comm 2 - AN/ARC-231 | AN/PRC-117F, fixed |
| 3 | Comm 3 - AN/ARC-231 | AN/PRC-117F, fixed |
| 4 | Comm 4 - AN/ARC-201 | AN/PRC-117F, fixed |
| TC | TC Coax | Empty. The Troop Commander can mount a radio of their own. |

- The pilot and the copilot use and set the four radios.
- The intercom, **Intercommunications system**, is connected when you get in. The pilot and the copilot hold its master stations. Which cabin seats are on it depends on the aircraft.
- The FMS gets a `COM`{: .mpd} page for the four radios: on and off, preset, channel, and the ear each one plays in. See [Flight Management System]({{ '/displays/fms/' | relative_url }}).

Without ACRE2 the `COM`{: .mpd} page is not available.

> There is no built-in support for TFAR in 0.8.0.
{: .note}

### cTab {#ctab}

With cTab loaded:

- The [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) shows cTab's blue force tracker: groups, vehicles and UAVs, and your own laser spot. Friendly groups can be hooked with the cursor.
- cTab map markers arrive on the [JVMF page]({{ '/displays/mfd/jvmf/' | relative_url }}) as messages, once each. From there one can be made a waypoint.

Both the original cTab and the 1erGTD version are recognised.

### USAF Mod {#usaf-mod}

The aircraft carries the settings that the USAF Mod's aerial refuelling looks for on a hose-and-drogue receiver. The H-60 only supplies the probe and its position: the tanker and the fuel transfer are the USAF Mod's. See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}).

### Reaction Forces {#reaction-forces}

With the Reaction Forces Creator DLC loaded, the MH-60M and the MH-60M DAP are added to the aircraft list of its Air Control mission.

### Other Mods

- Tools that edit standard pylons, by script or in Zeus, work on the MH-60M DAP's pylons.
- Boats from other mods that are built on the game's inflatable boats get the **Attach to Blackhawk** interaction. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}#boat).
- The **Load Cargo** interaction is added to every vehicle that can carry vehicle-in-vehicle cargo, not only to the H-60.

## Old vtx Names {#old-vtx-names}

In 0.8.0 every identifier moved from `vtx` to `hct`: classnames, functions, settings, keybinds and addon names. The mod includes a compatibility addon for content made before 0.8.0.

### What Still Works

- **Addon names.** Every old addon (CfgPatches) name exists, so a mission that lists them still loads.
- **Aircraft and crew.** Every old placeable classname is a hidden alias of the new class. Placed objects stay in the mission. The aliases are not shown in the editor or Zeus.
- **Stretchers.** `vtx_stretcher_1`, `vtx_stretcher_2`, `vtx_stretcher_3` and the `vtx_stretcher_item` item.
- **Functions.** The old function names point at the new functions. For example `vtx_uh60_misc_fnc_setDoorNumbers` calls `hct_h60_misc_fnc_setDoorNumbers`.
- **Four magazines.** `VTX_M230_Chaingun_L`, `VTX_M230_Chaingun_R`, `VTX_PylonRack_M261_DAGR` and `vtx_uh60_safe`.
- **Editor attributes.** Door numbers, engine cover markings, folded rotor and removed fuel probe are saved under the same keys as before.

| Aircraft or Unit | Old Name | New Name |
|---|---|---|
| UH-60M Blackhawk | `vtx_UH60M` | `hct_UH60M` |
| UH-60M Slick | `vtx_UH60M_SLICK` | `hct_UH60M_SLICK` |
| HH-60M MEDEVAC | `vtx_UH60M_MEDEVAC` | `hct_UH60M_MEDEVAC` |
| S-70i | `vtx_S70i` | `hct_S70i` |
| HH-60G/M Pavehawk | `vtx_HH60` | `hct_HH60` |
| MH-60M | `vtx_MH60M` | `hct_MH60M` |
| MH-60M DAP | `vtx_MH60M_DAP` | `hct_MH60M_DAP` |
| Pilot | `vtx_uh60_pilot` | `hct_h60_pilot` |
| Crew Chief | `vtx_uh60_doorgunner` | `hct_h60_doorgunner` |

The MH-60M DAP MLASS variant is retired. A mission that placed `vtx_MH60M_DAP_MLASS` gets a regular MH-60M DAP.

### What Does Not Carry Over

- **Other weapon and magazine names.** The aliases do not cover every old weapon and magazine classname. Check scripted loadouts and pylon loadouts.
- **CBA settings.** The old `vtx_*` setting names are not aliased. A mission or server that forces settings must use the new names. See [For Mission Makers]({{ '/mission/editor/' | relative_url }}#settings).
- **Player settings and keybinds.** Each player's H-60 settings and keybinds went back to their defaults once with 0.8.0 and must be set again.
- **The base class name.** There is no `vtx_H60_base`. A script that tests `isKindOf "vtx_H60_base"` must use `hct_H60_base`.
- **`typeOf` comparisons.** An aircraft placed with an old classname still reports the old classname. `isKindOf` with the new classname is true for it.
- **File paths.** They did not change. Paths still start with `\z\vtx\addons\`.

For new missions, use the `hct` names only.

## Multiplayer

- Every player and the server must load the same version of the H-60 and of the four required mods.
- Load only one of the Stable version and the Development branch at a time.
- Server admins coming from 0.7.x: the PBO set and file names changed in 0.8.0. Delete the old mod folder and copy the new one whole.
- The flight model runs on the machine of the crew member flying the aircraft, normally the pilot in the right seat.
- The waypoint list belongs to the group, not to the aircraft. The pilot and the copilot share a list only if they are in the same group. See [Points and Routes]({{ '/mission/points/' | relative_url }}).
- An FMS page is shared: when one crew member changes the page of an FMS, the rest of the crew sees the same page on that unit. The TAC map zoom and cursor are shared the same way.
- Force the mod's settings for all players with CBA's server or mission settings. The setting names are on the [For Mission Makers]({{ '/mission/editor/' | relative_url }}#settings) page.
