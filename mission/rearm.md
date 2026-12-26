---
title: Rearm and Refuel
lead: "Changing the loadout, rearming and refuelling on the ground, with the game's own tools and with ACE."
keywords: [rearm, refuel, pylons, loadout, ACE, ammo truck, fuel truck, FARP, countermeasures, flares, repair, ERFS, air-to-air refuelling, probe]
seats: [PLT, CPLT, CREW]
---

## Description

The H-60 has no rearm or refuel system of its own. It is rearmed, refuelled and repaired with the game's tools and with ACE, the same as any other vehicle. The mod adds two things: an interaction to slide a pylon along the wing, and a flight model that follows the fuel you put in.

## Rearm Methods

| Location | Method |
|---|---|
| Editor | The aircraft's pylon settings, with their presets. Only the MH-60M DAP has pylons. |
| Field, with ACE | ACE Pylons changes the DAP's pylon stores, if the mission allows it. ACE Rearm refills guns and flares from an ammunition vehicle. |
| Field, without ACE Rearm | The game's own ammunition vehicles and crates rearm the aircraft. |
| Script or Zeus | The pylons are standard game pylons. Anything that edits pylons works on them. |

### What There Is to Rearm

| Aircraft | Weapons |
|---|---|
| UH-60M Blackhawk, UH-60M Slick, MH-60M, HH-60G/M Pavehawk | Two M134 door miniguns, flares |
| HH-60M MEDEVAC, S-70i | Flares |
| MH-60M DAP | Two fixed M134 miniguns, two pylons, flares |

The stores, presets and weapons are described in the Weapons section: [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}), [Cannon]({{ '/weapons/cannon/' | relative_url }}), [Rockets]({{ '/weapons/rockets/' | relative_url }}), [Hellfire]({{ '/weapons/hellfire/' | relative_url }}) and [Door Guns]({{ '/weapons/doorguns/' | relative_url }}).

## Pylon Loadout {#pylon-loadout}

The MH-60M DAP has two pylons, one on each side. Each takes one store.

### In the Editor

1. Double-click the DAP to open its attributes.
2. Open the pylon settings.
3. Pick a preset, or pick a store for each pylon.
{: .steps}

### In the Field

Use ACE Pylons: the ACE interaction on the aircraft, from outside. Whether it is offered, and whether it needs an ammunition vehicle nearby, is set by the mission's ACE Pylons settings.

### Pylon Rules

- The M230 chain gun has a left and a right version. Each fits its own side only.
- Rocket pods and Hellfire racks fit either side.
- A changed store changes the aircraft's weight. The flight model follows it.

### Pylon Position {#pylon-position}

A loaded pylon can be moved forward or back along the wing.

1. Stand at the pylon.
2. Open the ACE interaction menu and choose **Adjust Pylon Position**.
3. Move the slider. The button shows **Pylon Position** in metres.
4. Press **OK**. **Reset** puts the pylon back.
{: .steps}

The interaction is offered only when the pylon carries a store and you are allowed to change the loadout with ACE Pylons.

## Fuel

Refuel on the ground from any fuel source: an ACE Refuel fuel vehicle and nozzle, or the game's own fuel vehicles and pumps. A script or Zeus can also set the fuel.

- The flight model reads the fuel the game holds. When the fuel is changed from outside, the tanks are filled to match.
- The quantity is shown on the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) and on the FUEL page of the [Flight Management System]({{ '/displays/fms/' | relative_url }}).
- The ERFS tank on the MH-60M and the MH-60M DAP adds capacity. Fitting or removing it changes how much the aircraft holds. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

The tanks, pumps and fuel cautions are described on the [Fuel System]({{ '/aircraft/fuel/' | relative_url }}) page.

### Air-to-Air Refuelling

The refuelling probe is a removable part. On an aircraft that has it, `R1`{: .vab} on the FUEL page of the FMS extends and retracts it, and the `PROBE`{: .mpd} line shows its state.

The mod has no tanker and does not move fuel through the probe by itself. The aircraft carries the settings that the USAF Mod's aerial refuelling looks for on a hose-and-drogue receiver: the refuel type, the probe position and the probe animation. The transfer itself is done by that mod. See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}) for the details.

## Countermeasures {#countermeasures}

Every aircraft carries one flare magazine of 60 flares. Flares are restocked by any rearm, with ACE or without. See [Survivability]({{ '/weapons/ase/' | relative_url }}).

## Repairs

Repair the aircraft with ACE Repair or the game's own repair vehicles. What a repair restores in the aircraft's systems is described on the [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}) page.

A broken hoist cable is a separate repair: use **Repair Hoist Hook** at the hoist. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}#rescue-hoist).

## Parts

The rescue hoist, the fuel probe, the cockpit doors and the ERFS tank are removed and fitted with ACE interactions on the airframe. You need a Toolkit. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).
