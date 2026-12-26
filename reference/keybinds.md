---
title: Keybind Reference
lead: "Every keybind the Hatchet H-60 adds, with its default, and the HeliSim, Hatchet Framework and game binds the aircraft uses."
keywords: [keybinds, bindings, controls, keys, defaults, hotas, cockpit controls, keyboard, reference, flir, weapons, hoist, mfd, helisim, flight director]
---

All binds are in the game's own controls menu, **Options > Controls**. Each section below is a category there. For which binds to set up first, the cockpit cursor and the flight controls, see [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).

Of the H-60's own binds, only **Help Mode** has a default key.

## H-60 Interface {#interface}

| Bind | Default | What It Does |
|---|---|---|
| **Help Mode** | <kbd>Left Ctrl</kbd>+<kbd>H</kbd> | Shows or hides the cockpit help labels. Acts when you release the key. See [Help Mode]({{ '/getting-started/controls/' | relative_url }}#help-mode). |

## H-60 Cockpit {#cockpit}

| Bind | Default | What It Does |
|---|---|---|
| **Landing Light Up** | Not bound | Turns the landing light forward, one step for each press |
| **Landing Light Down** | Not bound | Turns the landing light rearward, one step for each press |
| **Search Light Up** | Not bound | Turns the search light forward, one step for each press |
| **Search Light Down** | Not bound | Turns the search light rearward, one step for each press |
| **Search Light Left** | Not bound | Turns the search light left, one step for each press |
| **Search Light Right** | Not bound | Turns the search light right, one step for each press |

See [Lighting]({{ '/aircraft/lighting/' | relative_url }}).

## H-60 Multi-Function Display {#mfd}

| Bind | Default | What It Does |
|---|---|---|
| **Slew Cursor Up** | Not bound | Moves the MFD cursor up while held |
| **Slew Cursor Down** | Not bound | Moves the MFD cursor down while held |
| **Slew Cursor Left** | Not bound | Moves the MFD cursor left while held |
| **Slew Cursor Right** | Not bound | Moves the MFD cursor right while held |
| **Cursor Select** | Not bound | Opens the action menu on the item under the cursor. In the action menu, does the selected item. |

In the action menu, **Slew Cursor Up** and **Slew Cursor Down** move the selection. In the [CCFS]({{ '/displays/mfd/ccfs/' | relative_url }}) game they move your paddle. See [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}).

## H-60 FLIR {#flir}

For the pilot and the copilot.

| Bind | Default | What It Does |
|---|---|---|
| **FLIR Zoom In** | Not bound | One zoom step in |
| **FLIR Zoom Out** | Not bound | One zoom step out |
| **FLIR Slew Aim** | Not bound | Starts or stops slewing with the mouse from the cockpit. Works with a FLIR page on one of your MFDs. |
| **FLIR Slew Up** | Not bound | Slews up while held |
| **FLIR Slew Down** | Not bound | Slews down while held |
| **FLIR Slew Left** | Not bound | Slews left while held |
| **FLIR Slew Right** | Not bound | Slews right while held |
| **TDC Waypoint Set** | Not bound | Makes a waypoint at the point the FLIR is locked on |
| **TDC Slew Waypoint** | Not bound | Locks the camera on the current waypoint |
| **Copilot Camera** | Not bound | Copilot: opens or closes the fullscreen FLIR view |

See [FLIR]({{ '/targeting/flir/' | relative_url }}).

## H-60 Weapons {#weapons}

The fire, laser designator and **Next Weapon** keys work from the pilot and copilot seats only, and only with Master Arm set to arm.

<div class="table-wrap" markdown="1">

| Bind | Default | What It Does |
|---|---|---|
| **Master Arm** | Not bound | Toggles between safe and arm. Either pilot can press it. |
| **Next Weapon** | Not bound | Changes the weapon selected by the pilot |
| **Fire Selected Weapon** | Not bound | Fires the weapon selected by the pilot. Guns and ripple keep firing while the key is held. |
| **Fire APKWS** | Not bound | Fires one APKWS without selecting it |
| **Fire Rockets** | Not bound | Fires one Hydra rocket without selecting the pod |
| **Fire Laser [TOGGLE]** | Not bound | Switches the laser designator on or off |
| **Fire Laser [HOLD]** | Not bound | Laser designator on while held, off on release |
| **Fire Missile** | Not bound | Fires a missile. It picks the AGM-114K first, then the AGM-114N, then the APKWS. |
| **IZLID** | Not bound | Switches the IZLID infrared pointer on or off. Pilots and door gunners. Does not need Master Arm. |
| **IZLID [HOLD]** | Not bound | IZLID on while held, off on release |

</div>

The **Fire APKWS**, **Fire Rockets**, **Fire Missile** and laser keys leave your selected weapon and fire mode as they were.

See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}) and [Laser]({{ '/targeting/laser/' | relative_url }}).

## H-60 Hoist Operator {#hoist}

These work only for someone who can operate the hoist.

| Bind | Default | What It Does |
|---|---|---|
| **Deploy Hook** | Not bound | Deploys the hoist hook |
| **Stow Hook** | Not bound | Secures the hoist hook |
| **Cable Extend** | Not bound | Lowers the hook to the ground |
| **Cable Retract** | Not bound | Raises the hook to the helicopter |
| **Cable Extend (Analog)** | Not bound | Lowers the hook for as long as the key is held |
| **Cable Retract (Analog)** | Not bound | Raises the hook for as long as the key is held |
| **Stabilize Hoist Hook** | Not bound | Stops the hook from swinging too much |

See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).

## UH-60 HeliSim Cockpit Controls {#cockpit-controls}

One bind for each position of the start-up controls, for switch panels and button boxes. All are unbound by default. A bind sets its position; it does not step through positions. It moves the same control you would click and follows the same rules, so the control stays where it is if the aircraft does not allow the move.

| Control | Binds |
|---|---|
| No.1 Battery | **No.1 Battery - Off**, **No.1 Battery - On** |
| No.2 Battery | **No.2 Battery - Off**, **No.2 Battery - On** |
| APU CONT | **APU CONT - Off**, **APU CONT - On** |
| Fuel pump | **Fuel Pump - Off**, **Fuel Pump - APU Boost** |
| Air source | **Air Source - ENG**, **Air Source - Off**, **Air Source - APU** |
| No.1 generator | **No.1 Generator - Off**, **No.1 Generator - On** |
| No.2 generator | **No.2 Generator - Off**, **No.2 Generator - On** |
| APU generator | **APU Generator - Off**, **APU Generator - On** |
| Standby instrument | **Standby Instrument - Off**, **Standby Instrument - Arm** |
| Master ignition | **Master Ignition - Off**, **Master Ignition - On** |
| Engine starters | **Engine 1 Starter - Start**, **Engine 2 Starter - Start** |
| Engine 1 fuel system | **Engine 1 Fuel System - Off**, **Engine 1 Fuel System - DIR**, **Engine 1 Fuel System - XFD** |
| Engine 2 fuel system | **Engine 2 Fuel System - Off**, **Engine 2 Fuel System - DIR**, **Engine 2 Fuel System - XFD** |
| Rotor brake | **Rotor Brake - Off**, **Rotor Brake - On** |
| Engine 1 power control lever | **Engine 1 PCL - Off**, **Engine 1 PCL - Idle**, **Engine 1 PCL - Fly** |
| Engine 2 power control lever | **Engine 2 PCL - Off**, **Engine 2 PCL - Idle**, **Engine 2 PCL - Fly** |

See [Start-Up]({{ '/flying/startup/' | relative_url }}).

## HeliSim Flight Controls {#flight-controls}

These binds belong to BradMick's HeliSim. How to set them up for each kind of controller is in [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#flight-controls).

### Cyclic, Pedals and Collective

| Bind | Default | What It Does |
|---|---|---|
| **Keyboard Pitch Forward** | <kbd>W</kbd> | Keyboard cyclic, as a rate command |
| **Keyboard Pitch Backward** | <kbd>S</kbd> | |
| **Keyboard Roll Left** | <kbd>A</kbd> | |
| **Keyboard Roll Right** | <kbd>D</kbd> | |
| **Keyboard/Gamepad Pedal Left** | <kbd>Q</kbd> | Pedals on keys or gamepad buttons |
| **Keyboard/Gamepad Pedal Right** | <kbd>E</kbd> | |
| **HOTAS/Gamepad Pitch Forward**, **Backward** | Not bound | Cyclic on a joystick or gamepad stick axis |
| **HOTAS/Gamepad Roll Left**, **Right** | Not bound | |
| **HOTAS Pedal Left**, **Right** | Not bound | Pedals on an axis |
| **Mouse Pitch Forward**, **Backward** | Not bound | Cyclic on the mouse, as a rate command |
| **Mouse Roll Left**, **Right** | Not bound | |
| **Mouse Pedal Left**, **Right** | Not bound | Pedals on the mouse |
| **Collective Up**, **Collective Down** | Not bound | Collective on an axis |
| **Keyboard Collective Up** | <kbd>Left Shift</kbd> | Raises the collective while held |
| **Keyboard Collective Down** | <kbd>Left Ctrl</kbd> | Lowers the collective while held |

### Trim, Holds and Wheels

| Bind | Default | What It Does |
|---|---|---|
| **Force Trim** | Not bound | Hold to fly to a new attitude, release to trim there |
| **Force Trim Reset** | Not bound | Puts the trim back to the centre |
| **Altitude Hold** | Not bound | Turns the altitude hold on or off |
| **Attitude Hold** | Not bound | Does nothing in the H-60. The attitude hold is always on in flight. |
| **Hold Modes Off** | Not bound | Turns the altitude hold off |
| **Beep Trim Forward**, **Backward**, **Left**, **Right** | Not bound | Moves the trim slowly while held. With a flight director mode on, moves that mode's target. |
| **Altitude Beep Up**, **Altitude Beep Down** | Not bound | Do nothing in the H-60 |
| **Sticky Control Interrupt** | <kbd>Space</kbd> | With a sticky keyboard setting on: stops the key adding more control while held |
| **Parking Brake - Release/Set** | Not bound | Releases or sets the parking brake. Pilot and copilot. |
| **Tail Wheel - Unlock/Lock** | Not bound | Unlocks or locks the tail wheel. Pilot and copilot. |
| **Control Input Visualiser: Toggle** | <kbd>Ctrl</kbd>+<kbd>I</kbd> | Shows or hides the control input overlay |

### Flight Director

All are unbound by default. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

| Bind | What It Does |
|---|---|
| **FD Radar Altitude**, **FD Barometric Altitude**, **FD Altitude Preselect**, **FD Airspeed**, **FD Heading**, **FD Nav Coupled**, **FD Hover** | Turns the mode on or off |
| **FD Radar Altitude Up / Down**, **FD Barometric Altitude Up / Down**, **FD Altitude Preselect Up / Down**, **FD Airspeed Up / Down**, **FD Heading Up / Down** | Steps the mode's target up or down |
| **FD Radar Altitude Sync**, **FD Barometric Altitude Sync**, **FD Altitude Preselect Sync**, **FD Airspeed Sync**, **FD Heading Sync** | Sets the target to the aircraft's present value |
| **FD Radar Altitude Target**, **FD Barometric Altitude Target**, **FD Altitude Preselect Target**, **FD Airspeed Target**, **FD Heading Target** | Sets the target with an axis |

## Hatchet Interaction Framework {#hatchet}

These binds belong to the Hatchet Framework. See [Working the Cockpit]({{ '/getting-started/controls/' | relative_url }}#cockpit).

| Bind | Default | What It Does |
|---|---|---|
| **Interact** | <kbd>F</kbd> | Works the control you are looking at |
| **Previous Setting** | Mouse wheel up | Moves a switch, lever or knob one position |
| **Next Setting** | Mouse wheel down | Moves it one position the other way |
| **Mouse Cursor (Hold)** | <kbd>Right Win</kbd> | While held, the mouse moves a cockpit cursor instead of your view |
| **Mouse Cursor (Toggle)** | Not bound | The same, with one press |

## Game Bindings the H-60 Uses {#game}

These are Arma's own binds, in their usual categories.

| Arma Binding | What It Does in the H-60 |
|---|---|
| Turret stabilisation (default <kbd>Ctrl</kbd>+<kbd>T</kbd>) | The FLIR lock key |
| Pilot camera view | Pilot: opens and closes the fullscreen FLIR view |
| Zoom in, zoom out | FLIR zoom in the fullscreen view |
| Vision mode | Changes the FLIR vision mode |
| Next weapon, fire | Copilot, in the fullscreen FLIR view: change weapon and fire |
