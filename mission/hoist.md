---
title: Hoist, Rescue and Cargo
lead: "The rescue hoist and its operator, fast roping, stretchers, cabin cargo, boats and sling loads."
keywords: [hoist, rescue hoist, hoist operator, hook, cable, recover, fast rope, FRIES, stretcher, litter, cargo, vehicle in vehicle, CRRC, boat, sling load, MEDEVAC]
seats: [PLT, CPLT, CREW]
---

## Description

This page covers what the aircraft can pick up, carry and put down.

| Task | How | Aircraft |
|---|---|---|
| Lift or lower one person | [Rescue Hoist](#rescue-hoist) | Any aircraft with the hoist fitted |
| Put troops on the ground from the hover | [Fast Rope](#fast-rope) | All, with a FRIES bar |
| Carry a casualty lying down | [Stretcher](#stretcher) | Aircraft that take cabin cargo |
| Carry objects in the cabin | [Cabin Cargo](#cabin-cargo) | UH-60M Slick, HH-60M MEDEVAC, MH-60M, HH-60G/M Pavehawk, S-70i |
| Carry and drop a rubber boat | [Boat](#boat) | All |
| Carry a load under the aircraft | [Sling Load](#sling-load) | All, with the game's own sling loading |

Most of these use ACE interactions. The seats named on this page are described on the [Crew Stations]({{ '/aircraft/crew/' | relative_url }}) page.

## Rescue Hoist {#rescue-hoist}

The rescue hoist is above the right cabin door. It lowers a hook on a cable. The hook carries one person.

| | |
|---|---|
| Cable Length | 250 ft (76.2 m) |
| Winch Speed | 350 ft per minute, slowing to 50 ft per minute in the last 10 ft at each end |

The hoist is a removable part. If it is not fitted, none of the hoist actions are offered. Fitting and removing it is described under [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

### Who Can Operate It

- The pilot and the copilot.
- The hoist operator. See below.
- On the MH-60M DAP, the right crew chief while turned out.

Door gunners and passengers cannot operate the hoist. A passenger who sits in the **Door Right 1 (hoist controls)** seat does not get hoist control.

### Hoist Operator

The right crew member becomes the hoist operator. This works on every aircraft with the **Door Right 1 (hoist controls)** seat. The right crew seat is **Right Door Gunner**, **Right Crew Chief** on the S-70i, or **Right Window** on the HH-60M MEDEVAC.

Before you start, check that:

- you are in the right crew seat,
- the right cabin door is open,
- the hoist is fitted,
- the **Door Right 1 (hoist controls)** seat is empty.

1. Open the ACE self-interaction menu.
2. Choose **Enter Hoist Operator**. You move to the **Door Right 1 (hoist controls)** seat and become the aircraft's hoist operator.
3. Work the hoist.
4. Choose **Exit Hoist Operator** to go back to your crew seat.
{: .steps}

While you are on the hoist, your crew seat stays reserved for you. On an armed aircraft the right minigun is unmanned during hoisting.

> If you leave the hoist seat any other way, for example by changing seat or getting out, you stop being the hoist operator.
{: .note}

### Hoist Actions

The hoist actions are in the ACE self-interaction menu under **Rescue Hoist**.

<div class="table-wrap" markdown="1">

| Action | What It Does | When It Is Offered |
|---|---|---|
| **Deploy Hook** | Puts the hook on the cable. | The hoist is fitted and the hook is stowed. |
| **Lower Hook To Ground** | Lowers the hook to the ground, or 61 m at most. | The hook is deployed and the winch is not moving. |
| **Raise Hook To Heli** | Raises the hook to the hoist. | The hook is deployed and the winch is not moving. |
| **Stabilize Hook** | Stops the hook from swinging too much. It turns the hook to face the same way as the aircraft. | The hook is deployed. |
| **Recover Person** | Pulls the person in the hook into the aircraft. | Someone is in the hook, the hook is at the hoist and the right cabin door is not closed. |
| **Secure Hook** | Stows the hook. | The hook is at the hoist and empty. |
| **Move To Hook** | Moves you from your seat into the hook. Any occupant except the pilot can use it. | The hook is at the hoist and empty, and the right cabin door is not closed. |

</div>

**Working...** is shown while the winch runs after **Lower Hook To Ground** or **Raise Hook To Heli**. The winch cannot be stopped part way from the menu. Use the analog keybinds if you want to stop the hook at a height.

### Hoist Keybinds

The keybinds are in the game's controls menu, in the category **H-60 Hoist Operator**. None has a default key. They work only for someone who can operate the hoist.

| Keybind | What It Does |
|---|---|
| **Deploy Hook** | Deploys the hoist hook. |
| **Stow Hook** | Secures the hoist hook. |
| **Cable Extend** | Lowers the hook to the ground. |
| **Cable Retract** | Raises the hook to the helicopter. |
| **Cable Extend (Analog)** | Lowers the hook for as long as the key is held. |
| **Cable Retract (Analog)** | Raises the hook for as long as the key is held. |
| **Stabilize Hoist Hook** | Stops the hook from swinging too much. |

### Picking Someone Up

1. Hover over the person. Open the right cabin door.
2. **Deploy Hook**.
3. **Lower Hook To Ground**, or hold **Cable Extend (Analog)**.
4. The person on the ground gets into the hook. It is named **Rescue Hoist Hook** and has one seat.
5. **Raise Hook To Heli**, or hold **Cable Retract (Analog)**.
6. When the hook is at the hoist, choose **Recover Person**. The person in the hook can also use the ACE self-interaction **Get In Helicopter**.
7. **Secure Hook**.
{: .steps}

### Lowering Someone

1. Hover over the spot. Open the right cabin door.
2. **Deploy Hook**.
3. The person going down opens the ACE self-interaction menu and chooses **Rescue Hoist**, then **Move To Hook**.
4. **Lower Hook To Ground**, or hold **Cable Extend (Analog)**.
5. The person gets out of the hook on the ground.
6. **Raise Hook To Heli**, then **Secure Hook**.
{: .steps}

### Use Attach Script Setting

**Use Attach Script** is a CBA setting under **Hatchet H-60**, **Hoist**. It is off by default.

With it on, a person who takes the hook on the ground stays on foot with the hook attached. They are moved into the hook seat when the cable goes tight or when they are lowered from the aircraft, and put back on their feet near the ground. The hook then has an **Attach Hook** ACE interaction, and the person has a **Detach Hook** ACE self-interaction.

### If the Cable Breaks

If the cable breaks, the hook is lost and anyone in it falls. Use the ACE interaction **Repair Hoist Hook** at the hoist, from outside the aircraft, to get a new hook.

## Fast Rope {#fast-rope}

Every H-60 supports ACE fast roping. The aircraft needs a FRIES bar first.

- In the editor, tick **Equip helicopter with FRIES** in the aircraft's attributes.
- From a script, see [For Mission Makers]({{ '/mission/editor/' | relative_url }}#fries).

From a cabin passenger seat, three cockpit interactions run the ACE fast rope actions:

1. **Prepare FRIES**.
2. **Deploy Ropes**.
3. **Fast Rope**.
{: .steps}

An open cabin door cannot be closed onto deployed ropes. The hint reads **Door is blocked by FRIES**.

## Stretcher {#stretcher}

The **Stretcher** is an inventory item. It unfolds into a stretcher with one seat, for a casualty lying down.

1. Open the ACE self-interaction menu, then **Equipment**.
2. Choose **Unfold Stretcher**. The stretcher is placed in front of you.
3. Put the casualty on it.
4. Drag or carry the stretcher with ACE.
5. To pack it up, empty it and choose the ACE interaction **Fold Stretcher**.
{: .steps}

A stretcher can be loaded into the cabin as [Cabin Cargo](#cabin-cargo), with the casualty on it.

Mission makers can also place unfolded stretchers and the item in the editor. See [For Mission Makers]({{ '/mission/editor/' | relative_url }}#other-objects).

## Cabin Cargo {#cabin-cargo}

The cabin can carry objects as vehicle-in-vehicle cargo, up to 4,100 kg. This works on the UH-60M Slick, the HH-60M MEDEVAC, the MH-60M, the HH-60G/M Pavehawk and the S-70i. It does not work on the UH-60M Blackhawk or the MH-60M DAP.

### Loading

1. Stand outside the aircraft and open the ACE interaction menu on it.
2. Choose **Load Cargo**. You put your weapon away and walk.
3. Look at the object to load and press your fire button. A progress bar runs.
4. Scroll the mouse wheel to leave loading mode.
{: .steps}

The object must fit the cabin and be within the loading distance. Loading takes 2 seconds plus 1 second for each 100 kg of the object. People cannot be loaded this way.

A hint tells you why an object was refused: it cannot be carried, the cabin is too full, it is too far away, or someone else is already loading it.

### Unloading

Use the unload ACE interaction on the aircraft, or on the loaded object.

### Seats and Cargo

Some cabin seats are locked while cargo is aboard, and while someone is loading. Cargo cannot be carried while someone sits in one of those seats.

### Settings

The CBA settings are under **Hatchet H-60**, **Vehicle in Vehicle**.

| Setting | Default | Meaning |
|---|---|---|
| **Maximum Loading Distance** | 15 m | Cargo must be within this distance to be loaded. It can be set from 5 m to 50 m. |
| **Loading Time Factor** | 1 | Has no effect in 0.8.0. |

## Boat {#boat}

An inflatable boat can be fixed to the aircraft and dropped, for example over water. This works with the game's assault boats and rescue boats, and with boats from other mods that are built on them.

### Attaching

1. Put the empty boat within 10 m of the aircraft on the ground.
2. Open the ACE interaction menu on the boat and choose **Attach to Blackhawk**.
{: .steps}

The boat locks and is fixed to the aircraft. An aircraft carries one boat at a time. The boat must be empty: otherwise the hint reads **Boat is not empty**.

### Dropping

1. Fly low and slow to the drop point. The aircraft must be more than 2 m above the surface.
2. The pilot presses the game's **Rope Interaction** key, the same key that hooks a sling load.
{: .steps}

The boat drops from under the aircraft at the aircraft's speed and unlocks. While a boat is attached the aircraft cannot hook a sling load.

## Sling Load {#sling-load}

The aircraft keeps the game's own sling loading, with the hook point under the cabin. Use the game's **Rope Interaction** key as on any helicopter.

The mod adds nothing of its own to it: there is no cargo hook control in the cockpit, and the game's sling load panel is turned off on the aircraft's info panels.

> A modelled cargo hook with its cockpit controls is not implemented yet in 0.8.0.
{: .note}
