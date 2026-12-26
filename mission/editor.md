---
title: For Mission Makers
lead: "Setting up H-60 missions: classnames, waypoints, editor attributes, init scripts, the moving map and settings, with the 0.8.0 names."
keywords: [mission maker, editor, eden, zeus, classnames, hct, init, attributes, waypoints, livery, animateSource, FRIES, map list, tac.paa, CBA settings, server]
---

This page lists what a mission maker can set on an H-60 from the editor, an init field or a script. It describes release 0.8.0.

> In 0.8.0 every identifier moved from `vtx` to `hct`. Missions made with older versions keep loading through aliases. See [Compatibility]({{ '/mission/compatibility/' | relative_url }}#old-vtx-names) for what the aliases cover and what they do not.
{: .note}

## Waypoints {#waypoints}

The aircraft's waypoint list is the waypoint list of the player's group. To give a crew a route, give their group waypoints in the editor.

| Waypoint Property | Use in the Aircraft |
|---|---|
| Position | The point shown on the displays |
| Description | The name shown on the FMS and the displays |
| Order | The order of the list |

- The pilot and the copilot must be in the same group to share one list.
- The group's first waypoint, number 1 in the aircraft, cannot be deleted by the crew.
- Editor waypoints follow the game's rules: the group steps to the next one when its leader reaches a waypoint. Waypoints the crew make in the aircraft do not.
- There are no point types, lines, areas or stored routes to place in the editor.

To add a waypoint from a script, run this on the player's machine:

```sqf
["LZ HAWK", getMarkerPos "lz_hawk", ""] call hct_h60_fms_fnc_addWaypoint;
```

The arguments are the name shown in the aircraft, the position, and an optional waypoint name. The waypoint is added to the end of the local player's group list and to their MicroDAGR.

How the crew use the list is on the [Points and Routes]({{ '/mission/points/' | relative_url }}) page.

## Aircraft

The aircraft are under NATO, in the editor subcategory **Hatchet H-60 Pack**.

| Aircraft | Classname |
|---|---|
| UH-60M Blackhawk | `hct_UH60M` |
| UH-60M Slick | `hct_UH60M_SLICK` |
| HH-60M MEDEVAC | `hct_UH60M_MEDEVAC` |
| S-70i | `hct_S70i` |
| HH-60G/M Pavehawk | `hct_HH60` |
| MH-60M | `hct_MH60M` |
| MH-60M DAP | `hct_MH60M_DAP` |

Every aircraft inherits from `hct_H60_base`. Use it in scripts that must work for all variants:

```sqf
if (vehicle player isKindOf "hct_H60_base") then { /* ... */ };
```

The [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}) page describes each aircraft.

Two kinds of class exist in the files but are hidden from the editor and Zeus:

- The MH-60M DAP MLASS variant is retired. Its classname `hct_MH60M_DAP_MLASS` still exists and spawns a regular MH-60M DAP.
- The MH-60S classes are not supported in 0.8.0.

The aircraft starts cold, with the rotor stopped. Allow time for the [Start-Up]({{ '/flying/startup/' | relative_url }}). There is no simple or automatic start for players. The **Automatic Engine Startup (DEV)** action appears only with the Developer Mode setting on. It is a developer tool and not a supported way to start the aircraft.

## Crews

The mod adds two crew units.

| Unit | Classname |
|---|---|
| Pilot | `hct_h60_pilot` |
| Crew Chief | `hct_h60_doorgunner` |

Any other unit can crew the aircraft. The seats are described under [Crew Stations]({{ '/aircraft/crew/' | relative_url }}).

## Editor Attributes

Double-click the aircraft in the editor. The mod adds five attributes.

| Attribute | Effect |
|---|---|
| **Equip helicopter with FRIES** | Fits the ACE fast rope bar |
| **Door Numbers** | Two digits shown in the aft windows |
| **Engine Cover Markings** | A name painted on the engine cover |
| **Fold Rotor Blades** | Starts the aircraft with the rotor folded |
| **Remove Fuel Probe** | Removes the refuelling probe |

They are described under [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}), with the liveries and parts in the vehicle appearance settings.

The attributes are saved in the mission file under the same keys as before 0.8.0. A mission saved with an older version keeps its door numbers, markings, folded rotor and removed probe.

## Init Field and Scripts

Put these in the aircraft's init field, or run them from a script with the aircraft in place of `this`. Run each of them once, on the machine where the aircraft is local.

```sqf
if (local this) then {
    // your lines here
};
```

### Livery

Liveries are texture sources on the base aircraft. Apply one with the game's own function:

```sqf
[this, ["uh60m_usa", 1]] call BIS_fnc_initVehicle;
```

| Livery | Class |
|---|---|
| UH-60M (US Army) | `uh60m_usa` |
| UH-60M MEDEVAC (US Army) | `uh60m_usa_med` |
| UH-60 (Sweden) | `uh60_swe` |
| UH-60 MEDEVAC (Sweden) | `uh60_swe_med` |
| S-70A-9 (Australia) | `s70a9_aus` |
| S-70A-9 MEDEVAC (Australia) | `s70a9_aus_med` |
| MH-60M (Australia) | `mh60m_aus` |
| MH-60M Blackhawk | `mh60m` |
| MH-60S Seahawk | `mh60s` |
| HH-60W Pavehawk | `hh60g` |
| HH-60W Pavehawk (Firefighting) | `hh60g_fire` |

A livery clears the engine cover markings and the door numbers. Apply the livery first, then set those.

### Parts

Parts are animation sources. Set one with `animateSource`. The third argument `true` makes the change instant.

```sqf
this animateSource ["Hoist_hide", 0, true];   // fit the rescue hoist
this animateSource ["ERFS_show", 1, true];    // fit the ERFS tank
```

| Source | 0 | 1 |
|---|---|---|
| `Hoist_hide` | Hoist fitted | Hoist removed |
| `FuelProbe_show` | Probe removed | Probe fitted |
| `Cockpitdoors_Hide` | Cockpit doors fitted | Cockpit doors removed |
| `ERFS_show` | No ERFS tank | ERFS tank fitted |
| `Skis_show` | No skis | Skis fitted |
| `GunnerSeats_Hide` | Gunner seats fitted | Gunner seats removed and locked |
| `CabinSeats_1_Hide`, `CabinSeats_2_Hide`, `CabinSeats_3_Hide` | Seat row fitted | Seat row removed |
| `cabindoor_L`, `cabindoor_R` | Cabin door open | Cabin door closed |

- What is fitted at the start depends on the variant.
- Fitting the ERFS tank also removes the three cabin seat rows.
- Parts change the aircraft's weight.

### Door Numbers

```sqf
[this, "07"] call hct_h60_misc_fnc_setDoorNumbers;
```

Give a string of two digits. A character that is not a digit leaves that position blank.

### Engine Cover Markings

The markings are texture slot 19.

```sqf
this setObjectTextureGlobal [19, "\z\vtx\addons\uh60_misc\data\markings\markings_venom_ca.paa"];
```

| Marking | File Name in `\z\vtx\addons\uh60_misc\data\markings\` |
|---|---|
| Grim Reaper | `markings_grimreaper_ca.paa` |
| Gun Slinger | `markings_gunslinger_ca.paa` |
| Heavy Metal | `markings_heavymetal_ca.paa` |
| Iron Maiden | `markings_ironmaiden_ca.paa` |
| Razor's Edge | `markings_razorsedge_ca.paa` |
| Rude Dude | `markings_rudedude_ca.paa` |
| Thrasher | `markings_thrasher_ca.paa` |
| Thunderstruck | `markings_thunderstruck_ca.paa` |
| Venom | `markings_venom_ca.paa` |
| Student Driver | `markings_studentdriver.paa` |

For no markings, use `"a3\ui_f\data\IGUI\Cfg\Targeting\Empty_ca.paa"`. Do not use an empty string: the markings then show as white text.

> File paths still start with `\z\vtx\addons\`. Only identifiers were renamed in 0.8.0. The file paths did not change.
{: .note}

### Folded Rotor

```sqf
[this, 1, true] call hct_h60_misc_fnc_fold;   // fold, instant
[this, 0, true] call hct_h60_misc_fnc_fold;   // unfold, instant
```

Leave out `true` to play the folding animation.

### FRIES {#fries}

```sqf
[this] call ace_fastroping_fnc_equipFRIES;
```

This is ACE's own function. The crew then use the **Prepare FRIES**, **Deploy Ropes** and **Fast Rope** points in the cabin. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}#fast-rope).

### Weapon Loadouts

Pylon loadouts are set in the editor's pylon settings, as on any aircraft. Only the MH-60M DAP has pylons. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}#pylon-loadout).

## Rearming and Refuelling

The aircraft uses the game's and ACE's rearm, refuel and repair. Place the ammunition, fuel and repair vehicles your mission needs, and set the ACE Pylons options if crews are to change the DAP's loadout in the field. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}).

## Moving Map {#moving-map}

The [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) works on every terrain: its symbols, waypoints and cursor do not depend on the terrain. Only the picture under them does. The crew pick the picture with `CHART>`{: .mpd} on the TAC page. Each MFD keeps its own choice and starts on the topographic chart.

| Chart | What It Shows | Works On |
|---|---|---|
| `TOPO>`{: .mpd} | A topographic picture that ships with the mod | The terrains in the list below. On other terrains the chart is blank. |
| `SAT>`{: .mpd} | The terrain's own map picture, supplied by the terrain's author | Any terrain that has one |
| `CUST`{: .mpd} | A picture named `tac.paa` in the mission folder | Any mission that includes the file. Without the file the chart is black. |
| `OFF>`{: .mpd} | A black background | Everywhere |

### Supported Terrains

The mod ships a topographic picture for these terrains. It finds the picture by the terrain's internal world name, given in the second column.

<div class="table-wrap" markdown="1">

| Terrain | World Name |
|---|---|
| Al Rayak | `AlRayak` |
| Altis | `Altis` |
| Bukovina | `bukovina` |
| Chernarus | `Chernarus` |
| Desert | `Desert` |
| Diyala, Iraq | `DiyalaIraq` |
| Enoch (Livonia) | `Enoch` |
| Fapovo | `Fapovo` |
| Isla Abramia | `IslaAbramia` |
| Isla Duala | `IslaDuala` |
| Kunduz, Afghanistan | `KunduzAfghanistan` |
| Malden | `Malden` |
| Panthera | `Panthera` |
| PKL | `PKL` |
| Porto | `Porto` |
| Proving Grounds | `ProvingGrounds` |
| Pulau | `Pulau` |
| Rahmadi | `Rahmadi` |
| Sahrani | `Sahrani` |
| Southern Sahrani | `SouthernSahrani` |
| Stratis | `Stratis` |
| Takistan | `Takistan` |
| Takistan Mountains | `TakistanMount` |
| Tanoa | `Tanoa`, `Tanoa2` |
| United Sahrani | `UnitedSahrani` |
| Utes | `Utes` |
| Valtatie 5 (VT5) | `Vt5` |
| Virolahti (VT7) | `Vt7` |
| Zargabad | `Zargabad` |

</div>

> A terrain whose world name differs from the one in the table gets no topographic picture, even if it is the same place. If `TOPO>`{: .mpd} is blank on a terrain in this list, use `SAT>`{: .mpd} and report it on the [Discord]({{ site.links.discord }}).
{: .note}

### Adding a Map

For a terrain that is not in the list, or to show your own planning map:

1. Make a map picture and save it as `tac.paa`.
2. Put the file in the root of the mission folder, next to `mission.sqm`.
3. Tell your crews to press `CHART>`{: .mpd} on the TAC page and pick `CUST`{: .mpd}.
{: .steps}

The picture takes the place of the topographic picture, so it must cover the whole terrain, the same way the terrain's own map picture does.

A topographic picture for a new terrain can only be added to the mod itself. Ask on the [Discord]({{ site.links.discord }}).

### Other Terrain Data

The pictures are the only terrain data in the mod. It ships no airport, runway or navigation aid data. The location stores of the Flight Management System read the terrain's own named places within 15 km of the aircraft, so they work on any terrain that has named places.

## Settings

The mod's CBA settings can be set for a mission or a server in the usual CBA ways. These are the setting names.

<div class="table-wrap" markdown="1">

| Setting | Name | Values |
|---|---|---|
| Developer Mode | `hct_h60_devMode` | true or false. Default false. |
| HMD Default Mode | `hct_h60_anvishud_defaultMode` | -1 Off, 1 Imperial, 3 Metric. Default -1. |
| HMD Color | `hct_h60_anvishud_settingColor` | Colour. |
| HMD Brightness (%) | `hct_h60_anvishud_settingBrightness` | 0 to 1. Default 0.6. |
| Animate Turret | `hct_h60_flir_setting_animateTurret` | true or false. Default true. |
| FLIR Aim Slew Block Mouse | `hct_h60_flir_setting_AimSlewBlockMouse` | true or false. Default true. |
| Sync Delay | `hct_h60_flir_setting_syncDelay` | 0.001 to 0.1. Default 0.015. |
| FLIR Aim Slew Speed | `hct_h60_flir_setting_AimSlewSpeed` | 0.01 to 100. Default 1. |
| FLIR Aim Slew Pan Speed | `hct_h60_flir_setting_AimXFactor` | 0.01 to 100. Default 1. |
| FLIR Key Slew Speed | `hct_h60_flir_setting_KeySlewSpeed` | 0.01 to 100. Default 1. |
| FLIR Key Slew Pan Speed | `hct_h60_flir_setting_KeyXFactor` | 0.01 to 100. Default 1. |
| FLIR Slew Deadzone | `hct_h60_flir_setting_SlewDeadzone` | 0 to 20. Default 5. |
| Use Attach Script | `hct_h60_hoist_setting_useAttachScript` | true or false. Default false. |
| Enable JVMF Default Messages | `hct_h60_jvmf_defaults` | true or false. Default true. |
| Maximum Loading Distance | `hct_h60_ace_viv_loadDistance` | 5 to 50. Default 15. |
| Loading Time Factor | `hct_h60_ace_viv_timeFactor` | 0.1 to 10. Default 1. Has no effect in 0.8.0. |

</div>

What each setting does is on the [Addon Settings]({{ '/getting-started/settings/' | relative_url }}) page. The old `vtx_*` setting names do not work any more.

The HeliSim flight model has its own settings, under **BradMick's HeliSim**. They are described on the same page.

## Other Objects {#other-objects}

| Object | Classname | Use |
|---|---|---|
| Stretcher (unfolded) | `hct_h60_stretcher_1`, `hct_h60_stretcher_2`, `hct_h60_stretcher_3` | A stretcher with one seat. The three differ in the casualty's pose. |
| Stretcher (item) | `hct_h60_stretcher_item` | The inventory item that unfolds into a stretcher |
| Blackhawk Hoist | `hct_hoist` | The rescue hoist as a loose part, to fit in the field |
| Blackhawk Fuel Probe | `hct_fuelProbe` | The refuelling probe as a loose part |
| Blackhawk Cockpit Doors | `hct_cockpitdoors` | The cockpit doors as a loose part |
| Blackhawk ERFS Tank | `hct_erfs` | The ERFS tank as a loose part |
| Blackhawk Service Platform | `hct_serviceplatform` | A maintenance stand, for scenery |

The loose parts are carried with ACE and can be loaded as ACE cargo. Fitting them is described under [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

## Other Mods

ACRE2, cTab and other mods the aircraft works with are listed on the [Compatibility]({{ '/mission/compatibility/' | relative_url }}) page.
