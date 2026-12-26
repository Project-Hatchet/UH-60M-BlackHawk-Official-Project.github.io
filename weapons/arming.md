---
title: Master Arm and Weapon Selection
lead: "What each aircraft carries, Master Arm, selecting and firing weapons from each seat, the weapons page, pylon loadouts and jettison."
keywords: [master arm, safe, arm, weapon select, next weapon, fire selected, weapons page, wpns menu, wpn ctrl, station control, pylons, loadout, presets, jettison, keybinds]
seats: [PLT, CPLT]
---

> Weapon action switch functions, where each crew member actions one weapon type with its own switch position, are not implemented yet in 0.8.0. Weapons are selected with the **Next Weapon** keybind or the base game's weapon keys, as described on this page.
{: .note}

## What Each Aircraft Carries

| Aircraft | Door Guns | Pilot Weapons | Laser Designator | IZLID IR Pointer |
| --- | --- | --- | --- | --- |
| UH-60M Blackhawk | 2 M134 miniguns | None | No | No |
| UH-60M Slick | 2 M134 miniguns | None | No | No |
| HH-60M MEDEVAC | None | None | No | No |
| MH-60M | 2 M134 miniguns | None | Yes | Yes |
| MH-60M DAP | None (the miniguns point forward) | 2 fixed M134 miniguns, 2 pylons | Yes | Yes |
| HH-60G/M Pavehawk | 2 M134 miniguns | None | Yes | No |
| S-70i | None | None | No | No |

The MH-60M DAP is the only aircraft with pylons. Most of this page is about the DAP. Every aircraft also carries countermeasure flares; see [Survivability]({{ '/weapons/ase/' | relative_url }}).

| Weapon | Page |
| --- | --- |
| Door miniguns, DAP fixed miniguns | [Door Guns]({{ '/weapons/doorguns/' | relative_url }}) |
| M230 chain gun | [M230 Chain Gun]({{ '/weapons/cannon/' | relative_url }}) |
| Hydra 70 rockets, APKWS | [Hydra 70 Rockets]({{ '/weapons/rockets/' | relative_url }}) |
| AGM-114 Hellfire | [AGM-114 Hellfire]({{ '/weapons/hellfire/' | relative_url }}) |
| Laser designator | [Laser]({{ '/targeting/laser/' | relative_url }}) |

## Engagement Sequence

Every engagement from the pilot seats follows the same order:

1. **Sensor**: for a guided weapon, deploy the FLIR and put it on the target. For guns and unguided rockets, point the aircraft at the target.
2. **Weapon**: select the weapon.
3. **Armed**: set Master Arm to arm.
4. **Laser**: for a guided weapon, check the channels and switch the laser on.
5. **Fire**.
{: .steps}

## Master Arm {#master-arm}

Master Arm has two positions, safe and arm. It is one switch for the whole aircraft, and either pilot can change it.

| Control | Where |
| --- | --- |
| **Master Arm** keybind | **Controls > H-60 Weapons**. Toggles between safe and arm. |
| FMS | `MSN SYS`{: .mpd}, then the weapons systems page, then `R5`{: .vab} `MASTER ARM`{: .mpd}. See [Flight Management System]({{ '/displays/fms/' | relative_url }}). |
| MFD | `R5`{: .vab} on the weapon station control page. The key has no label on the display; the interaction names it MASTER_ARM. |

With Master Arm at safe:

- the H-60 weapon keybinds do nothing: **Next Weapon**, **Fire Selected Weapon**, **Fire APKWS**, **Fire Rockets**, **Fire Missile** and the two **Fire Laser** keybinds;
- when Master Arm goes back to safe, the pilot's own fire key is blocked as well. The pilot sees the ACE safety hint when the block goes on and when it comes off.

Master Arm does not affect the door guns, the IZLID IR pointer, the countermeasure flares or jettison.

## Selecting a Weapon {#select}

The pilot's weapons are the fixed miniguns and every pylon assigned to the pilot. A weapon is selected in one of two ways:

- The **Next Weapon** keybind. It steps the pilot's selection through the weapons on the aircraft. It works from the pilot and copilot seats, and only with Master Arm at arm.
- The base game's next weapon key, from the seat that owns the weapon.

The fire mode, for example the minigun rate or the rocket pod's single and ripple, is changed with the base game's fire mode key.

On the weapons page a red triangle marks the selected weapon. On the MH-60M DAP the helmet display shows the name and rounds of the selected weapon, with an aiming mark for its type. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).

## Firing {#firing}

| Seat | How to Fire |
| --- | --- |
| Pilot | The base game's fire key fires the selected weapon. The H-60 weapon keybinds also work. |
| Copilot | The H-60 weapon keybinds fire the pilot's weapons, so a pilot must be in the pilot seat. The copilot fires pylons assigned to the copilot with the base game's next weapon and fire controls, also from the fullscreen FLIR view. |
| Door gunners | Their own gun only. See [Door Guns]({{ '/weapons/doorguns/' | relative_url }}). |

### Weapon Keybinds {#keybinds}

The weapon keybinds are in the game's controls menu, in the category **H-60 Weapons**. None has a default key. The fire, laser designator and Next Weapon keys work from the pilot and copilot seats only, and only with Master Arm set to arm.

| Keybind | What It Does |
| --- | --- |
| **Master Arm** | Toggle between safe and arm. |
| **Next Weapon** | Change the weapon selected by the pilot. |
| **Fire Selected Weapon** | Fire the weapon currently selected by the pilot. Guns and Ripple keep firing while the key is held, for up to 10 seconds for each press. |
| **Fire APKWS** | Fire one APKWS without selecting it. |
| **Fire Rockets** | Fire one Hydra rocket without selecting the pod. |
| **Fire Laser [TOGGLE]** | Toggle the laser designator on and off. |
| **Fire Laser [HOLD]** | Laser designator on while held, off on release. |
| **Fire Missile** | Fire a missile. It picks the AGM-114K first, then the AGM-114N, then the APKWS. |
| **IZLID** | Toggle the IZLID IR pointer. |
| **IZLID [HOLD]** | IZLID IR pointer on while held, off on release. |

**Fire APKWS**, **Fire Rockets**, **Fire Missile** and the laser keys leave your selected weapon and fire mode as they were.

The full list of keybinds is in [Keybinds]({{ '/reference/keybinds/' | relative_url }}).

## The Weapons Page {#weapons-page}

The weapons page is part of the FLIR page on the DAP's MFDs.

1. Open the FLIR page.
2. Press `T1`{: .vab} `WPNS MENU`{: .mpd}.
{: .steps}

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cbdb6becdd.png' | relative_url }}" alt="Weapons page with the pylon picture and the PRI CHAN, ALT CHAN, TRAJ and WPN CTRL keys">

The lower part of the page is a picture of the aircraft's stores:

- `LSR`{: .mpd}: the laser designator.
- `GUNS`{: .mpd}, with rounds remaining.
- `CM`{: .mpd}: countermeasures, with the number remaining.
- A picture for each loaded pylon. A gun shows `30`{: .mpd} and its rounds. A rocket pod shows its type code and the rockets left. A Hellfire rack shows one missile shape for each missile left.
- A red triangle marks the selected weapon.
- A red cross over a pylon means the station is hung.

With a missile selected, the right side of the page shows `PRI CHAN`{: .mpd}, `ALT CHAN`{: .mpd} and `TRAJ`{: .mpd}. Press the key beside each to change it. See [AGM-114 Hellfire]({{ '/weapons/hellfire/' | relative_url }}).

| Key | Label | Goes To |
| --- | --- | --- |
| `T1`{: .vab} | `DCLT PAGE`{: .mpd} | Back to the plain FLIR page |
| `T6`{: .vab} | `LSR MENU`{: .mpd} | The laser page. See [Laser]({{ '/targeting/laser/' | relative_url }}#codes). |
| `R6`{: .vab} | `WPN CTRL`{: .mpd} | The weapon station control page |

The FMS weapons systems page lists the weapon on each pylon with its rounds, and the countermeasures.

### Weapon Station Control {#station-control}

The `WPN STN CONTROL ASSIGN`{: .mpd} page gives a pylon to the pilot or to the copilot. At spawn every pylon belongs to the pilot.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cf1675a456.png' | relative_url }}" alt="Weapon station control page with PILOT and COPILOT keys for each pylon">

1. On the weapons page press `R6`{: .vab} `WPN CTRL`{: .mpd}.
2. Press `PILOT`{: .mpd} or `COPILOT`{: .mpd} beside `LEFT INBOARD`{: .mpd} or `RIGHT INBOARD`{: .mpd}.
3. Press `RETURN`{: .mpd} to go back.
{: .steps}

The pylon keeps its store and its rounds when it changes hands.

The DAP has inboard pylons only. The outboard keys do nothing.

## Pylon Loadouts {#loadouts}

The DAP has two pylons, one on each side. Each pylon takes one of these stores.

| Name in the Loadout Menu | Load | Pylon |
| --- | --- | --- |
| M230 HEDP [H60] | 30 mm chain gun, 300 rounds | Left or right. Each side has its own gun |
| 19x Hydra 70 M151 HE [H60] | 19 rockets | Either |
| 19x Hydra 70 M229 HE [H60] | 19 rockets | Either |
| 19x Hydra 70 M282 HEI [H60] | 19 rockets | Either |
| 19x Hydra 70 M278 IR Illumination [H60] | 19 rockets | Either |
| 19x Hydra 70 M255A1 Flechette [H60] | 19 rockets | Either |
| 19x Hydra 70 M264 Smoke [H60] | 19 rockets | Either |
| 19x APKWS [H60] | 19 laser-guided rockets | Either |
| 4x AGM-114K [H60] | 4 Hellfire missiles | Either |
| 4x AGM-114N [H60] | 4 Hellfire missiles | Either |

### Presets

| Preset | Left Pylon | Right Pylon |
| --- | --- | --- |
| Default | M230 | Hydra 70 M229 |
| 30mm + APKWS | M230 | APKWS |
| Rocket | Hydra 70 M229 | Hydra 70 M229 |
| APKWS | APKWS | APKWS |
| Hellfire | AGM-114K | AGM-114K |
| APKWS + Hellfire | APKWS | AGM-114K |
| Empty | Nothing | Nothing |

### Changing the Loadout

In the editor:

1. Double-click the DAP to open its attributes.
2. Open the pylon settings.
3. Pick a preset, or pick a store for each pylon.
{: .steps}

During a mission, the loadout is changed with ACE Pylons, if the mission allows it. Use the ACE interaction on the aircraft from outside. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}).

### Pylon Position

A loaded pylon can be moved forward or back along the wing.

1. Stand at the pylon.
2. Open the ACE interaction menu and choose **Adjust Pylon Position**.
3. Move the slider. The button shows **Pylon Position** in metres.
4. Press **OK**. **Reset** puts the pylon back.
{: .steps}

The interaction needs the same conditions as an ACE Pylons loadout change.

## Jettison {#jettison}

**Jettison All Stores** is a cockpit interaction for the pilots. It drops every store on the pylons. The M230 guns stay on the aircraft.

> Jettison does not check Master Arm, and it cannot be undone.
{: .warning}
