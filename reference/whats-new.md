---
title: What's New in 0.8
lead: "The big changes since 0.7.10, the last release, with links to where each is explained."
keywords: [whats new, new, changes, release, 0.8, 0.8.0, helisim, flight model, hct, vtx, keybinds, hoist operator, hydra, rockets, eicas, cautions, helmet display, door guns, flir, developer mode]
---

> Version 0.8.0 needs **BradMick's HeliSim 1.6.1** or later. See [Installation]({{ '/getting-started/installation/' | relative_url }}).
{: .note}

## Read First {#read-first}

- **Every identifier moved from `vtx` to `hct`** (Hatchet): classnames such as `hct_UH60M` and `hct_MH60M_DAP`, functions, CBA settings, keybinds and addon names. Missions made with older versions keep working through hidden aliases.
- **Your H-60 addon settings and keybinds reset to their defaults once.** Set them again. See [Addon Settings]({{ '/getting-started/settings/' | relative_url }}).
- **All H-60 keybinds are now in the game's own controls menu.** Bind these again: the parking brake (HeliSim's **Parking Brake - Release/Set**), the tail wheel lock (HeliSim's **Tail Wheel - Unlock/Lock**), **Help Mode** (H-60 Interface) and **Copilot Camera** (H-60 FLIR). See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).
- The editor, Zeus and Addon Options categories are now named **Hatchet H-60**.
- **Server admins:** the PBO set and the file names changed. Delete the old mod folder and copy the new one whole.

## Flying

- **The H-60 now flies on HeliSim.** The old engine, flight director and flight model addons are gone, and Arma's Advanced and Standard flight models are no longer used. See [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}).
- **Engines, rotor, drivetrain, fuel, hydraulics and electrics** run on HeliSim, with the full APU, engine start and shutdown sequence in the cockpit. Simple Startup is gone. See [Start-Up]({{ '/flying/startup/' | relative_url }}) and [Shutdown]({{ '/flying/shutdown/' | relative_url }}).
- **A flight model fitted to UH-60A flight test data** at 18,000 lb: pedal position by airspeed, pitch attitude and stick position in cruise, and a hover that sits 2.4 degrees left side low.
- **Torque follows gross weight and air density**, and the aircraft loses speed with altitude.
- **The flight controls are mixed** as the UH-60's mixing unit mixes them: cyclic and tail rotor pitch come in with collective. Centred pedals hold the nose straight on the ground, the hover takes about a third left pedal, and the pedals are neutral at 90 kt.
- **Keyboard and mouse fly through HeliSim's rate command**: a key or the mouse asks for a rate, and the aircraft holds its attitude on release. Auto pedal and auto taxi are available for keyboard pilots. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#flight-controls).
- **SAS, attitude hold, altitude hold, heading hold and turn coordination** are HeliSim's. The attitude hold is a pure attitude hold at every speed. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).
- **The wheels are HeliSim's**: struts, tyre grip, braked main wheels and a castoring tail wheel with a lock. The aircraft taxis on the rotor's push, the pedals turn it on the ground, and the parking brake holds it on a slope.

## The Aircraft

- **The backup hydraulic pump is modelled.** It needs AC power, recharges the APU accumulator after a start, and comes on when a main pump loses pressure. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}).
- **APU accumulator.** An APU start needs pressure in it. The **Hand Pump APU Accumulator** interaction in the cabin refills it with no electrical power, and **Check Accumulator Pressure** reads it.
- **Hoist operator role.** The right crew chief can enter the hoist station by ACE self interaction and becomes the aircraft's hoist operator, on every variant with the pendant seat. Passengers in the "(hoist controls)" seat no longer get hoist control. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).
- MEDEVAC window seats and S-70i crew chief seats start turned in. See [Crew Stations]({{ '/aircraft/crew/' | relative_url }}).
- **The MH-60M DAP MLASS variant is retired.** Missions that placed one keep working: the old classname spawns a regular MH-60M DAP. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).
- Attaching a removed part (rescue hoist, fuel probe, cockpit doors, ERFS tank) works while you are still carrying it.
- Vehicle-in-vehicle loading no longer unloads the carrier by mistake.

## Displays

- **The EICAS cautions and advisories are drawn in seven boxes**, newest first, with paging on the two lower boxes. Several messages have new wording. See [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}).
- **New cautions and advisories:** `APU ACCUM LOW`{: .mpd}, `PRIME BST PUMP ON`{: .mpd}, `PRI SERVO 1 FAIL`{: .mpd}, `PRI SERVO 2 FAIL`{: .mpd} and `STAB DEGRADED`{: .mpd}. See [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}).
- Removed cautions the aircraft does not have: `HULL INTEGRITY CRIT`{: .mpd}, `LEFT STN HANG`{: .mpd}, `RIGHT STN HANG`{: .mpd}, `FLIR FAIL`{: .mpd}, `MFD BUS ERR`{: .mpd} and `EGI FAIL`{: .mpd}.
- **MASTER CAUTION** acknowledges only cautions that have been showing for two seconds, and acknowledges for the whole crew.
- EICAS cautions and advisories now show for every crew member, not only for whoever owns the aircraft.
- **One helmet display for every H-60.** The MH-60M keeps its waypoint, FLIR line-of-sight and weapon aiming symbols on top. Its old display, the DVE hover page and the decluttered modes are retired. If your **HMD Default Mode** was "Imperial Decluttered" or "Metric Decluttered", set it again. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).
- The FLIR and sling camera picture on the MFDs keeps its proportions on any monitor, including ultrawide.
- Diagonal streaks across the MFDs that turned with your view are gone.
- A damaged MFD's flicker no longer leaves the screen on the wrong page.

## Sensors and Targeting

- **Both pilots can no longer slew the FLIR at the same time.** Whoever opens the fullscreen FLIR first has control. See [FLIR]({{ '/targeting/flir/' | relative_url }}).
- The FLIR lock no longer grabs a vehicle far off that you were not looking at, and one press no longer locks and releases at once.
- The copilot's fullscreen FLIR opens in the selected vision mode. Leaving the aircraft in the fullscreen FLIR no longer leaves its camera behind.
- FLIR track waypoints created from the FMS no longer complete on their own. See [Points and Routes]({{ '/mission/points/' | relative_url }}).

## Weapons

- **Hydra 70 rocket pods by warhead:** M151 high explosive, M229, M282 high explosive incendiary, M278 infrared illumination, M255A1 flechette and M264 smoke, picked in the loadout menu. The rockets come from the AH-64D project, with its models, motor smoke and flight behaviour. See [Rockets]({{ '/weapons/rockets/' | relative_url }}).
- **New weapon sounds** for the M230, the Hellfire, the Hydra and the APKWS.
- The rocket weapon is named **M261**, after its pod. **M299** is the Hellfire launcher.
- **Door minigun firing arcs match the real mount limits:** 1.5 degrees up and 55 down, 81 degrees aft, the left gun to dead ahead and the right gun to 78 degrees forward. Cabin, kneeling, DAP passenger, S-70i and MH-60S GAU-21 seat firing arcs now apply. See [Door Guns]({{ '/weapons/doorguns/' | relative_url }}).
- Ripple fire works with the **Fire Selected Weapon** key, and the helmet display's weapon name and fire mode stay correct after a fire keybind. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).

## Controls and Settings

- **Developer Mode** setting (**Hatchet H-60 > Developer**): a live HeliSim state panel, script debug messages and the **Automatic Engine Startup (DEV)** action, which is not a supported way to start the aircraft. See [Addon Settings]({{ '/getting-started/settings/' | relative_url }}).
- The hoist hook, IR laser and cockpit switch keybinds no longer trigger while you are not in an H-60.
- **Stabilize Hook** and the hoist winch keys work for crew who do not own the aircraft.
- Every player-facing name, tooltip and hint comes from the stringtables, so the pack can be translated.

The complete list, with every earlier release, is in the [Changelog]({{ '/reference/changelog/' | relative_url }}).
