---
title: Crew Stations
lead: "The seats on each aircraft, what each one can do, and how you move between them."
keywords: [crew, pilot, copilot, crew chief, door gunner, hoist operator, MFOS, turn out, cabin doors, door seats, troop commander, passengers, MEDEVAC, seats, move to cabin, move to cockpit]
seats: [PLT, CPLT, CREW]
---

## Crew Station Functions

Every aircraft has a pilot in the right seat and a copilot in the left seat. Both pilot seats have the same cockpit.

| | Pilot `PLT`{: .seat .seat-plt} | Copilot `CPLT`{: .seat} |
|---|---|---|
| Seat | Right | Left |
| Arma role | Driver | Copilot turret |
| Flight controls | Yes | With Arma's **Take Controls** action |
| Cockpit switches, engine start and shutdown | Yes | Yes |
| MFDs, FMS and flight director panel | Yes, own side | Yes, own side |
| Parking brake and tail wheel lock | Yes | Yes |
| MASTER CAUTION acknowledge | Yes | Yes, it counts for the whole crew |
| Rescue hoist | Yes | Yes |
| Helmet display | Yes | Yes |

The systems are common to the aircraft. The engines, the fuel, the electrical and hydraulic systems, the cautions and advisories, and every switch position are the same for both pilots. The page shown on each MFD and FMS unit belongs to that pilot's side. The panels are shown on the [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}).

## Seats on Each Aircraft

The table lists the seats behind the cockpit by the names the game shows.

<div class="table-wrap" markdown="1">

| Aircraft | Crew Seats | Door Seats | Other Cabin Seats |
| --- | --- | --- | --- |
| UH-60M Blackhawk | Left Door Gunner, Right Door Gunner | None | Troop Commander, 10 passengers |
| UH-60M Slick | Left Door Gunner, Right Door Gunner | Door Right 1 (hoist controls), Door Right 2, Door Left 1, Door Left 2 | None |
| HH-60M MEDEVAC | Left Window, Right Window | Door Right 1 (hoist controls), Door Right 2, Door Left 1, Door Left 2 | 5 cabin seats, 4 passengers |
| MH-60M | Left Door Gunner, Right Door Gunner | Door Right 1 (hoist controls), Door Right 2, Door Left 1, Door Left 2 | Troop Commander, 5 cabin seats |
| MH-60M DAP | L Crew Chief, R Crew Chief | Door Right 2, Door Left 1 | None |
| HH-60G/M Pavehawk | Left Door Gunner, Right Door Gunner | Door Right 1 (hoist controls), Door Right 2, Door Left 1, Door Left 2 | Troop Commander, 5 cabin seats |
| S-70i | Left Crew Chief, Right Crew Chief | Door Right 1 (hoist controls) | None |

</div>

The five cabin seats are named **Cabin (left center 1)**, **Cabin (left center 2)**, **Cabin (right, front)**, **Cabin (right center 1)** and **Cabin (right center 2)**.

### What Each Seat Can Do

| Seat | What It Does |
| --- | --- |
| Pilot, copilot | Fly the aircraft and work the cockpit. Both can run the rescue hoist. |
| Left and Right Door Gunner | Fire the M134 door minigun. See [Door Guns]({{ '/weapons/doorguns/' | relative_url }}). |
| Left and Right Window (MEDEVAC) | Crew seat at the gunner's window. No gun is fitted. Can turn out and fire a personal weapon. |
| Left and Right Crew Chief (S-70i) | Crew seat at the gunner's window, without a gun. Can turn out and fire a personal weapon. |
| L and R Crew Chief (DAP) | Aft crew station. Can fire a personal weapon. See [DAP Aft Crew Station](#dap-aft-crew-station). |
| Door seats | Sit in the cabin doorway. Can fire a personal weapon. Locked while the door on that side is closed. |
| Cabin seats | Kneeling positions on the cabin floor. Can fire a personal weapon. |
| Troop Commander | Passenger seat. No personal weapon. |
| Passengers | Ordinary passenger seats. |

The crew chief seats at the gun stations are MFOS (Martin Baker) seats.

On the UH-60M Blackhawk the three rows of cabin seats can be hidden in the editor: **Hide Cabin Seats (Front)**, **Hide Cabin Seats (Middle)** and **Hide Cabin Seats (Rear)**. A hidden row locks its passenger seats. Fitting the ERFS tank hides the rear row. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}#components).

### MEDEVAC Seating

The HH-60M MEDEVAC and the MH-60M each mark four cabin seats as ACE patient seats. ACE Medical uses them when you load a casualty into the aircraft. The other aircraft have no patient seats set.

A casualty can also ride on a stretcher loaded into the cabin as cargo. The stretcher is described on the [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}) page.

## Turn In and Turn Out

Door gunners, the MEDEVAC window seats and the S-70i crew chiefs turn in and out with the game's own **Turn In** and **Turn Out** actions.

- A door gunner who is turned out is at the gun.
- The MEDEVAC window seats and the S-70i crew chief seats start turned in. Turn out when you want to lean out of the window.

Cabin sound follows this: door gunners and window seats are muffled when turned in and hear the full slipstream when turned out.

## DAP Aft Crew Station

The MH-60M DAP has no cabin seating. It has two crew chief seats at the back of the cabin and two door seats for emergency passengers, for example a downed aircrew.

The crew chief seats do not use the game's Turn Out action. They use two ACE self-interactions instead.

1. Sit in **L Crew Chief** or **R Crew Chief**.
2. Open the ACE self-interaction menu and choose **Turn Out**. You move to the cargo door sill on your side.
3. Choose **Turn In** to go back to your seat.
{: .steps}

While you are turned out, your seat stays reserved for you. Nobody else can take it. The door sill positions cannot be entered any other way.

The right crew chief can run the rescue hoist while turned out.

## Hoist Operator

The right crew chief becomes the hoist operator. This works on every aircraft with the **Door Right 1 (hoist controls)** seat. The right crew seat is **Right Door Gunner**, **Right Crew Chief** on the S-70i, or **Right Window** on the MEDEVAC.

Before you start, check that:

- you are in the right crew seat,
- the right cabin door is open,
- the hoist is fitted,
- the **Door Right 1 (hoist controls)** seat is empty.

Then:

1. Open the ACE self-interaction menu.
2. Choose **Enter Hoist Operator**. You move to the **Door Right 1 (hoist controls)** seat and become the aircraft's hoist operator.
3. Work the hoist.
4. Choose **Exit Hoist Operator** to go back to your crew seat.
{: .steps}

While you are on the hoist, your crew seat stays reserved for you. On an armed aircraft the right minigun is unmanned during hoisting.

> If you leave the hoist seat any other way, for example by changing seat or getting out, you stop being the hoist operator.
{: .note}

Who can operate the hoist:

- the pilot and the copilot,
- the hoist operator,
- on the MH-60M DAP, the right crew chief while turned out.

Door gunners and passengers cannot operate the hoist. A passenger who sits in the **Door Right 1 (hoist controls)** seat does not get hoist control.

The hoist actions, keybinds and a pickup procedure are on the [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}) page.

## Cabin Doors

### Opening and Closing

- From outside: use the ACE interaction **Open/Close cabin door** at the door handle.
- From inside the cabin: use the **Left Door** or **Right Door** cockpit interaction at the door handle.

The cockpit doors open from outside with the ACE interaction **Open/Close cockpit door**.

### Doors and Door Seats

- The door seats on one side are locked while the cabin door on that side is closed. Open the door to use them.
- A door cannot be moved while someone sits in a door seat on that side. The hint reads **Door is blocked**.
- An open door cannot be closed onto deployed fast ropes. The hint reads **Door is blocked by FRIES**.

## Changing Seats

Both moves are cockpit interactions. You work them like any other cockpit control: see [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}#working-the-cockpit).

| Interaction | Where | What It Does |
| --- | --- | --- |
| Move To Cabin | Pilot and copilot seats | Moves you to a free cabin seat. It tries the door gunner seats first, then the Troop Commander seat, then the other seats. |
| Move To Cockpit | Door gunner seats and cabin passenger seats | Moves you to the pilot seat if it is empty, otherwise to the copilot seat. It is shown only while one of the two is empty. |

You can also use the game's own seat change actions or ACE **Change Seats**.

The aircraft keeps its state when the crew changes. Switch positions, engine and rotor state, and acknowledged cautions stay as they were when another pilot takes over.

## Other Cabin Tasks

From any cabin seat, the ACE self-interaction menu also has **Check Accumulator Pressure** and, when the APU accumulator is low and the aircraft has no electrical power, **Hand Pump APU Accumulator**. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}#apu-accumulator).
