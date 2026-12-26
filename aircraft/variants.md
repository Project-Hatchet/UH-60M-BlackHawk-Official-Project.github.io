---
title: Variants and Customisation
lead: "Every H-60 that ships in 0.8.0, and what you can change on it: livery, markings, fitted parts and the DAP's pylon loadout."
keywords: [variants, classnames, UH-60M, MH-60M, DAP, HH-60M, MEDEVAC, Pavehawk, S-70i, livery, markings, door numbers, ERFS, hoist, fuel probe, skis, garage, pylons, presets]
---

The Hatchet H-60 adds seven aircraft. The military aircraft are in the editor and in Zeus under **BLUFOR > NATO > Hatchet H-60**. The S-70i is a civilian aircraft. All seven share one airframe, one cockpit and one flight model. They differ in seats, weapons and fitted equipment.

You can change an aircraft in three places:

- **In the editor or the Virtual Garage**, before the mission: livery, parts, pylons and the editor attributes.
- **In the field**, with ACE interaction on the aircraft: markings, door numbers and removable parts.
- **By script**: see [For Mission Makers]({{ '/mission/editor/' | relative_url }}).

## Variants

<div class="table-wrap" markdown="1">

| Aircraft (Editor Name) | Classname | Role | Cabin Seats | Armament | Notable Equipment |
| --- | --- | --- | --- | --- | --- |
| UH-60M Blackhawk | `hct_UH60M` | Troop transport | 2 door gunners, Troop Commander, 10 passengers | 2 M134 door miniguns | Cabin seat rows can be hidden. No FLIR. |
| UH-60M Slick | `hct_UH60M_SLICK` | Cargo transport | 2 door gunners, 4 door seats | 2 M134 door miniguns | Empty cabin for vehicle-in-vehicle cargo |
| HH-60M MEDEVAC | `hct_UH60M_MEDEVAC` | Medical evacuation | 2 window seats, 4 door seats, 5 cabin seats, 4 passengers | None | Rescue hoist, vehicle-in-vehicle cargo |
| MH-60M | `hct_MH60M` | Special operations transport | 2 door gunners, Troop Commander, 4 door seats, 5 cabin seats | 2 M134 door miniguns | FLIR, laser designator, IZLID, radar, fuel probe, ERFS tank, rescue hoist, vehicle-in-vehicle cargo |
| MH-60M DAP | `hct_MH60M_DAP` | Gunship | 2 crew chiefs (aft crew station), 2 door seats | 2 fixed forward M134 miniguns, 2 pylons (M230, Hydra 70, APKWS, Hellfire) | FLIR, laser designator, IZLID, radar, fuel probe, ERFS tank, rescue hoist |
| HH-60G/M Pavehawk | `hct_HH60` | Combat search and rescue | 2 door gunners, Troop Commander, 4 door seats, 5 cabin seats | 2 M134 door miniguns | FLIR, laser designator, fuel probe, ERFS tank, rescue hoist, vehicle-in-vehicle cargo |
| S-70i | `hct_S70i` | Civilian utility | 2 crew chiefs, 1 door seat | None | Rescue hoist, vehicle-in-vehicle cargo. No missile warning. |

</div>

Every aircraft also has a pilot and a copilot, and carries 60 countermeasure flares.

The seats are described in [Crew Stations]({{ '/aircraft/crew/' | relative_url }}). The weapons start at [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).

### Equipment at Spawn

| Aircraft | Rescue Hoist | Fuel Probe | ERFS Tank | Cabin Doors |
| --- | --- | --- | --- | --- |
| UH-60M Blackhawk | Not fitted | Not fitted | Not fitted | Closed |
| UH-60M Slick | Not fitted | Not fitted | Not fitted | Closed |
| HH-60M MEDEVAC | Fitted | Not fitted | Not fitted | Closed |
| MH-60M | Fitted | Fitted | Fitted | Open |
| MH-60M DAP | Fitted | Fitted | Fitted | Open |
| HH-60G/M Pavehawk | Fitted | Fitted | Fitted | Open |
| S-70i | Fitted | Not fitted | Not fitted | Open |

### Notes for Mission Makers

- All classnames start with `hct_`. Missions made before 0.8.0 with the old `vtx_` classnames keep working. The old names are hidden aliases of the new ones.
- The MH-60M DAP MLASS variant was retired in 0.8.0. It no longer appears in the editor, Zeus or the Virtual Garage. A mission that already placed one keeps working: the old classname spawns a regular MH-60M DAP. A saved MLASS pylon loadout is ignored.
- The crew classes are `hct_h60_pilot` (Pilot) and `hct_h60_doorgunner` (Crew Chief).

## In the Editor

### Liveries

The pack has eleven liveries. All of them are defined on the common base aircraft, so every variant can wear any of them. Pick one in the Virtual Garage or in the editor's **Edit Vehicle Appearance** window (right-click the aircraft).

| Livery | Author |
|---|---|
| UH-60M (US Army) | seven10 |
| UH-60M MEDEVAC (US Army) | seven10 |
| UH-60 (Sweden) | seven10 |
| UH-60 MEDEVAC (Sweden) | seven10 |
| S-70A-9 (Australia) | seven10 |
| S-70A-9 MEDEVAC (Australia) | seven10 |
| MH-60M (Australia) | seven10 |
| MH-60M Blackhawk | Lost/Xovolovo |
| MH-60S Seahawk | RiverX |
| HH-60W Pavehawk | Xovolovo |
| HH-60W Pavehawk (Firefighting) | Xovolovo |

A livery changes the main hull, the tail, the small exterior parts and the fuel probe. It also clears the engine cover markings and the door numbers. Set those again after you change the livery.

### Components

The Virtual Garage and the **Edit Vehicle Appearance** window also list these parts. Which ones are fitted at the start depends on the variant.

| Option | What It Does |
|---|---|
| Hide Hoist | Removes the rescue hoist. |
| Show Skis | Fits skis to the landing gear. |
| Hide Left Cockpit Door, Hide Right Cockpit Door | Removes one cockpit door. |
| Show ERFS | Fits the Extended Range Fuel System tank in the cabin. It takes the place of the cabin seats. See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}). |
| Hide Gunner Seats | Removes the two gunner seats and locks them. |
| Close L Cabin Door, Close R Cabin Door | Starts with that cabin door closed. |
| Hide Cabin Seats (Front), (Middle), (Rear) | UH-60M Blackhawk only. Removes one row of cabin seats and locks its passenger seats. |

Removing or fitting a part changes the aircraft's weight.

### Attributes

Double-click an H-60 in the editor to open its attributes. The pack adds these.

| Attribute | What It Does |
|---|---|
| Equip helicopter with FRIES | Fits the ACE Fast Rope Insertion Extraction System. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}). |
| Door Numbers | A 2-digit number, marked with white tape in the aft windows of the cabin doors. Enter a space for a blank. |
| Engine Cover Markings | Picks one of the [engine cover markings](#engine-cover-markings). |
| Fold Rotor Blades | The aircraft starts with the rotor blades and stabilator folded. |
| Remove Fuel Probe | The aircraft starts without the refuelling probe. |

### Pylons

Only the MH-60M DAP has pylons. It has two, one on each side, and you load them in the **Pylons** section of the editor attributes. The presets are:

| Preset | Left Pylon | Right Pylon |
|---|---|---|
| Empty | Empty | Empty |
| Default | M230 chain gun | M261 rocket pod |
| 30mm + APKWS | M230 chain gun | M261 pod with APKWS |
| Rocket | M261 rocket pod | M261 rocket pod |
| APKWS | M261 pod with APKWS | M261 pod with APKWS |
| Hellfire | 4 Hellfire | 4 Hellfire |
| APKWS + Hellfire | M261 pod with APKWS | 4 Hellfire |

The DAP's two fixed forward M134 miniguns are not pylon stores. They are always fitted.

The pylons can be loaded again during a mission. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}). The weapons themselves are on the [Cannon]({{ '/weapons/cannon/' | relative_url }}), [Rockets]({{ '/weapons/rockets/' | relative_url }}) and [Hellfire]({{ '/weapons/hellfire/' | relative_url }}) pages.

## In the Field

Walk up to the aircraft and hold your ACE interaction key. The points below appear on the airframe. Some of them need a **Toolkit** in your inventory.

### Door Numbers

<img src="{{ '/images/uh60m/guides-customisation-055e22647d.png' | relative_url }}" alt="Two Change number tape points in the aft window of a cabin door">

Each cabin door has two **Change number tape** points in its aft window, one for each digit. Pick **Set to 0** to **Set to 9**. A change shows on both doors.

### Engine Cover Markings

**Change Markings** is next to each engine cowl, below the main rotor. The options are:

- None
- Grim Reaper
- Gun Slinger
- Heavy Metal
- Iron Maiden
- Razor's Edge
- Rude Dude
- Thrasher
- Thunderstruck
- Venom
- Student Driver

> The developer tool **Automatic Engine Startup (DEV)** puts the Student Driver marking on the aircraft, and **Change Markings** is then no longer offered on it.
{: .note}

### Removable Parts

<img src="{{ '/images/uh60m/guides-customisation-7f19a6fde9.png' | relative_url }}" alt="Open/Close cockpit door and Remove Cockpit Doors points on the cockpit door">

You can take these parts off the aircraft and put them back. You need a Toolkit. Each action takes 5 seconds.

| Part | Actions | Where | Object Name | Aircraft |
|---|---|---|---|---|
| Fuel probe | Remove Fuel Probe, Attach Fuel Probe | Right side of the nose, low | Blackhawk Fuel Probe (`hct_fuelProbe`) | All |
| Rescue hoist | Remove Rescue Hoist, Attach Rescue Hoist | At the hoist, above the right cabin door | Blackhawk Hoist (`hct_hoist`) | All |
| Cockpit doors | Remove Cockpit Doors, Attach Cockpit Doors | At the right cockpit door | Blackhawk Cockpit Doors (`hct_cockpitdoors`) | All |
| ERFS tank | Remove ERFS Tank, Attach ERFS Tank | In the cabin | Blackhawk ERFS Tank (`hct_erfs`) | MH-60M and MH-60M DAP |

To remove a part:

1. Carry a Toolkit.
2. Use the **Remove** action on the aircraft. A progress bar runs for 5 seconds.
3. The part comes off and you carry it in your hands, as an ACE carried object. Put it down, or load it into a vehicle as ACE cargo.
{: .steps}

To attach a part:

1. Carry a Toolkit.
2. Bring the part close to the aircraft. Within 3 m of you is close enough. You can still be carrying it.
3. Use the **Attach** action on the aircraft. The part object is used up.
{: .steps}

The **Attach** action is not offered if the part is already fitted or no part object is near you.

A removed part is a normal object. You can move it to another aircraft and attach it there. Mission makers can also place the parts in the editor or Zeus.

Attaching the ERFS tank hides the rear row of cabin seats and locks its four seats. The aircraft's weight and fuel capacity follow the tank.

<img src="{{ '/images/uh60m/guides-customisation-9c0cb11eb2.png' | relative_url }}" alt="Remove Fuel Probe point on the nose">

<img src="{{ '/images/uh60m/guides-customisation-6578dc2e7f.png' | relative_url }}" alt="Remove Rescue Hoist point at the hoist">

### Skis

**Install Skis** and **Uninstall Skis** are on the right side of the aircraft, low by the landing gear. They need no Toolkit.

### Folding the Rotor

**Fold** folds the main rotor blades, the stabilator and the tail rotor. It needs a Toolkit and a rotor that has stopped. The same point then reads **Unfold**.

### Doors From Outside

<img src="{{ '/images/uh60m/guides-customisation-83a98d872c.png' | relative_url }}" alt="Open/Close cabin door point on the cabin door handle">

- **Open/Close cabin door** is on each cabin door handle.
- **Open/Close cockpit door** is on each cockpit door.

A cabin door does not move while someone sits in one of its door seats. An open cabin door cannot be closed while FRIES ropes are deployed. See [Crew Stations]({{ '/aircraft/crew/' | relative_url }}#cabin-doors).

### Other Points

- **Check Accumulator Pressure** reads the APU accumulator. It is in the aircraft's main ACE menu from outside, and in the self-interaction menu from a cabin seat. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}#apu-accumulator).
- **Attach to Blackhawk** is on an empty rubber boat within 10 m of an H-60. It attaches the boat to the aircraft. One boat per aircraft.
- **Repair Hoist Hook**, **Load Cargo** and the fast rope actions are on the [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}) page.

> The settings of the pack, including the developer and FLIR options, are on the [Settings]({{ '/getting-started/settings/' | relative_url }}) page.
{: .note}
