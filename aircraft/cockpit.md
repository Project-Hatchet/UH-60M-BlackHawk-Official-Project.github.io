---
title: Cockpit Tour
lead: "The controls you can work in the cockpit, by panel, and how the interaction system and Help Mode show them."
keywords: [cockpit, panel, switches, upper console, lower console, instrument panel, battery, APU, generator, fuel pump, air source, power control lever, PCL, rotor brake, parking brake, master caution, flight director, FMS, MFD, wipers, help mode, interaction, labels]
seats: [PLT, CPLT]
---

Both pilot seats have the same cockpit, and either pilot can work every control on this page. The controls are common to the aircraft: a switch one pilot moves is moved for the other pilot too.

## Working the Cockpit

The cockpit is clickable. The Hatchet Framework draws the controls you can use. It works in first-person view only.

1. Look at a control. A marker and the control's name appear on it when the centre of your view is close enough.
2. For a **button**, press **Interact** (default <kbd>F</kbd>). The label shows the key in brackets.
3. For a **switch or lever**, press **Previous Setting** or **Next Setting** (default mouse wheel up and down). The screen shows which position each key selects.
4. For a **knob**, use the same two keys to turn it one step, or hold **Interact** and move your view to turn it smoothly.
{: .steps}

A control does not move if the aircraft does not allow it. For example, a power control lever will not go to FLY while the other engine is still starting.

Hold **Mouse Cursor (Hold)** (default Right <kbd>Win</kbd>) to point at controls with a mouse cursor. The interaction keys, the cursor and the label settings are described in [Controls]({{ '/getting-started/controls/' | relative_url }}) and [Settings]({{ '/getting-started/settings/' | relative_url }}).

Most switches on this page also have keybinds, one for each position, in the game's controls menu under **UH-60 HeliSim Cockpit Controls**. A keybind moves the switch the same way a click does, and the same limits apply. The full list is on the [Keybinds]({{ '/reference/keybinds/' | relative_url }}) page.

### Help Mode

In a pilot seat, the top left of the screen shows "Press ... For Help" with your Help Mode key.

1. Press **Help Mode** (default Left <kbd>Ctrl</kbd> + <kbd>H</kbd>).
2. The screen lists the interaction keys and a short start-up hint.
3. The battery switches and both FMS units get a label in the cockpit, so you can find where the start-up begins.
4. Press **Help Mode** again to hide it.
{: .steps}

While Help Mode is on, a **Toggle player body** point appears in front of you. Use it to hide your own body if it blocks your view of the lower console.

The FMS start-up and shutdown checklist pages also put numbered labels on the switches they name. On the start-up pages a label is green when that step is done and red when it is not. See [Flight Management System]({{ '/displays/fms/' | relative_url }}).

> If the cockpit labels stop appearing, use the **Redraw Interactions** action in the scroll-wheel menu. It rebuilds the interaction display.
{: .note}

## Upper Console

The upper console is above the windshield. It holds the electrical, APU and fuel switches, the engine control quadrant and the lighting controls. The names below are the labels the interaction system shows.

### Electrical, APU and Air

| Control | Positions | Function |
|---|---|---|
| NO.1 BATT, NO.2 BATT | OFF, ON | Connect each battery to the battery bus. |
| NO.1 GEN, NO.2 GEN | OFF, ON | Arm the main generators. They give power with the rotor above 85% Nr. |
| APU GEN | OFF, ON | Puts the APU generator on line while the APU is up to speed. |
| APU CONT | OFF, ON | Starts and stops the APU. |
| AIR SCE | ENG, OFF, APU | Selects the bleed air source for the engine starters. |
| STBY INST | OFF, ARM | Arms the standby instrument so it runs on battery power. |
| NO.1 EGI, NO.2 EGI | OFF, ON | Not simulated. The switches move only. |
| RADAR ALTIMETER | OFF, ON | Not simulated. The switch moves only. |

These switches are explained in [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}).

### APU Lamp Panel

The small lamp panel on the upper console is the APU panel. Three of its lamps work in 0.8.0. The other lamps are not simulated.

| Lamp | Lit When |
| --- | --- |
| APU ON | The APU is up to speed. |
| APU FAIL | The APU is damaged, or **APU CONT** is **ON** and the start could not happen: no fuel for the APU, or too little accumulator pressure. |
| ACC LOW | The APU accumulator is below 2,600 psi, and until it is full again. |

### Fuel

| Control | Positions | Function |
|---|---|---|
| Fuel Pump | OFF, APU BOOST | **APU BOOST** feeds fuel to the APU. The APU does not run without it. |
| NO.1 FUEL BOOST PUMP, NO.2 FUEL BOOST PUMP | OFF, ON | Show the `BOOST PUMP 1 ON`{: .mpd} and `BOOST PUMP 2 ON`{: .mpd} advisories. They have no other effect in 0.8.0. |

See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}).

### Engine Control Quadrant

| Control | Positions | Function |
|---|---|---|
| NO.1 ENG PCL, NO.2 ENG PCL | OFF, IDLE, FLY | The power control levers. A lever takes 8 seconds to travel from IDLE to FLY. Setting one lever to FLY takes the other with it when that engine is running at idle. A lever does not go to FLY while the rotor brake is on, or while the other engine is still starting. |
| NO.1 FUEL SYS, NO.2 FUEL SYS | OFF, DIR, XFD | The fuel selector for each engine: off, its own tank, or the other tank. |
| NO.1 Engine Starter, NO.2 Engine Starter | Push button | Starts the engine's starter. One press is enough. |
| Rotor Brake | OFF, ON | The lever above the upper console. Stops the rotor below 50% Nr. |

<img src="{{ '/images/uh60m/guides-engine-startup-rotor-brake-auto-start-and-cold-start-panel-485b7c7b8c.png' | relative_url }}" alt="The rotor brake lever above the upper console">

See [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}). The start itself is on the [Startup]({{ '/flying/startup/' | relative_url }}) page.

### Lights and Wipers

| Control | Positions | Function |
|---|---|---|
| Collision lights | OFF, ON | The red anti-collision lights on the tail. |
| Position lights | OFF, ON | The red and green position lights. |
| Cockpit light | OFF, ON | The cockpit light and the cabin light together. |
| Upper Console Light, Lower Console Light, Instrument Panel Light | Knob | Brightness of that panel's lighting, in steps. |
| Wipers | OFF, ON | Moves the windshield wipers. This is an animation only. |

See [Lighting]({{ '/aircraft/lighting/' | relative_url }}).

## Instrument Panel

| Control | Function |
|---|---|
| MFDs | Four multi-function displays, two for each pilot. Every bezel key is a clickable point. See [Using the MFDs]({{ '/displays/mfd/' | relative_url }}). |
| Master Caution | The **MASTER CAUTION** capsule on the master warning panel above each pilot's outboard MFD. Click it to acknowledge the cautions. See [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}). |
| Flight director panel | One for each pilot. The mode buttons are **RALT Hold**, **ALTP Mode**, **ALT Hold**, **IAS Hold**, **HDG Hold**, **FMS Couple** and **Hover Hold**. The five knobs are **RALT Select**, **ALTP Select**, **ALT Select**, **IAS Select** and **HDG Select**: turn a knob to set the target and press it to set the target to the present value. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}). |
| Engine Ignition | The ignition key, **OFF** or **ON**. Both starters need it at **ON**. |
| Standby instrument | A display only. It runs on a live battery bus with either **STBY INST** at **ARM** or AC power, and takes 70 seconds to boot each time it gets power. |

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-500a5fb6a1.png' | relative_url }}" alt="Master warning panel with the ENG OUT, MASTER CAUTION and LOW ROTOR RPM lights">

The master warning panel also has the **#1 ENG OUT**, **#2 ENG OUT** and **LOW ROTOR R.P.M.** warning lights. They are lights only.

## Lower Console and Between the Seats

| Control | Function |
|---|---|
| FMS units | One for each pilot. The line keys and the keypad keys are clickable points. See [Flight Management System]({{ '/displays/fms/' | relative_url }}). |
| Jettison All Stores | A point between the seats. Drops every pylon store except the M230 chain gun. It does something only on an aircraft with pylons. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}). |
| Move To Cabin | Moves you to a free cabin seat. See [Crew Stations]({{ '/aircraft/crew/' | relative_url }}#changing-seats). |

## Parking Brake and Tail Wheel Lock

Both are controls of BradMick's HeliSim. Only the pilot and the copilot can work them.

- **Parking brake.** Click the **Parking Brake** handle in the cockpit, or bind **Parking Brake - Release/Set**. It is set when the aircraft spawns. `PARKING BRAKE ON`{: .mpd} shows on the EICAS while it is set.
- **Tail wheel lock.** Bind **Tail Wheel - Unlock/Lock**. It is locked when the aircraft spawns. There is no switch to click for it in the cockpit.

Both keybinds are in the game's controls menu under **HeliSim Flight Controls**. They have no default key.

> Changed in 0.8.0: the old H-60 parking brake keybind is gone. Bind HeliSim's **Parking Brake - Release/Set** instead.
{: .note}

## Cyclic and Collective

The cyclic and collective grips have no clickable points. Their functions are keybinds.

| Function | Keybind Group |
|---|---|
| Force trim, beep trim, altitude hold, attitude hold and the flight director modes | **HeliSim Flight Controls** |
| Master arm, weapon selection, firing and the laser | **H-60 Weapons** |
| FLIR slew and zoom | **H-60 FLIR** |
| MFD cursor | **H-60 Multi-Function Display** |

Each pilot also has a **Landing Light** point and a **Search Light** point. Click one to switch that light on or off. Scroll or drag it to aim the light. See [Lighting]({{ '/aircraft/lighting/' | relative_url }}).

## Cabin

From a cabin seat you can work two kinds of point:

- **Left Door** and **Right Door** at the cabin door handles, each with **Open** and **Closed**.
- **Move To Cockpit**, shown while the pilot seat or the copilot seat is empty.

The door gunner seats have their own points for the minigun. See [Door Guns]({{ '/weapons/doorguns/' | relative_url }}).

## Not Simulated

The cockpit model has more switches, knobs and circuit breakers than the ones listed here. A control that shows no label when you look at it is not simulated in 0.8.0.
