---
title: Controls and Bindings
lead: "Where the H-60's keybinds are, how to work the clickable cockpit and Help Mode, and how to set up HeliSim's flight controls for keyboard, mouse, gamepad or HOTAS."
keywords: [keybinds, bindings, controls, hotas, joystick, gamepad, keyboard, mouse, collective, cyclic, pedals, hatchet, interact, cursor, help mode, helisim, force trim, parking brake, tail wheel]
---

All keybinds are in the game's own controls menu: **Options > Controls**. Pick a category in the list at the top. None of the H-60 keybinds is under **Configure Addons** any more. You can change binds from the main menu or in a mission.

| Category | What Is in It |
|---|---|
| Hatchet Interaction Framework | The cockpit cursor, for working switches, levers, knobs and buttons |
| HeliSim Flight Controls | Cyclic, pedals and collective for each control scheme, trim, altitude hold, the flight director, the parking brake and the tail wheel lock |
| UH-60 HeliSim Cockpit Controls | One bind for each position of the start-up switches and levers, for button boxes and switch panels (optional) |
| H-60 Interface | Help Mode |
| H-60 Cockpit | Landing light and search light direction |
| H-60 Multi-Function Display | The MFD cursor |
| H-60 FLIR | FLIR zoom, slew, waypoint keys and the copilot's fullscreen view |
| H-60 Weapons | Master Arm, weapon selection, fire keys, the laser designator and the IZLID |
| H-60 Hoist Operator | Hook and cable keys |

The complete list, with every default, is in the [Keybind Reference]({{ '/reference/keybinds/' | relative_url }}).

## Bind These First {#first}

| Bind | Category | Default | Why |
|---|---|---|---|
| Your cyclic, pedals and collective | HeliSim Flight Controls | Keyboard only | See [Flight Controls](#flight-controls). |
| **Parking Brake - Release/Set** | HeliSim Flight Controls | Not bound | Releases or sets the parking brake. You can also click the handle in the cockpit. |
| **Tail Wheel - Unlock/Lock** | HeliSim Flight Controls | Not bound | The tail wheel is locked at spawn. It has no switch in the cockpit, so this bind is the only way to unlock it. |
| **Interact** | Hatchet Interaction Framework | <kbd>F</kbd> | Presses the button you are looking at. |
| **Previous Setting**, **Next Setting** | Hatchet Interaction Framework | Mouse wheel up, mouse wheel down | Moves a switch, lever or knob one position. |
| **Help Mode** | H-60 Interface | <kbd>Left Ctrl</kbd>+<kbd>H</kbd> | Shows or hides the cockpit help labels. |

Both pilots can use the parking brake and tail wheel binds.

## Working the Cockpit {#cockpit}

The cockpit is clickable. The Hatchet Framework draws the controls you can use. It works in first-person view only.

| Bind | Default | What It Does |
|---|---|---|
| **Interact** | <kbd>F</kbd> | Works the control you are looking at |
| **Previous Setting** | Mouse wheel up | Moves a switch, lever or knob one position |
| **Next Setting** | Mouse wheel down | Moves it one position the other way |
| **Mouse Cursor (Hold)** | <kbd>Right Win</kbd> | While held, the mouse moves a cursor instead of your view |
| **Mouse Cursor (Toggle)** | Not bound | The same, with one press |

1. Look at a control. A marker and the control's name appear on it when the centre of your view is close enough.
2. For a button, press **Interact**. The label shows the key in brackets.
3. For a switch or lever, press **Previous Setting** or **Next Setting**. The screen shows which position each key selects.
4. For a knob, use the same two keys to turn it one step, or hold **Interact** and move your view to turn it smoothly. The screen shows "Scroll or drag to spin".
{: .steps}

A control does not move if the aircraft does not allow it. For example, a power control lever does not go to FLY while the other engine is still starting.

### The Mouse Cursor {#mouse-cursor}

Hold **Mouse Cursor (Hold)** to get a mouse cursor for the cockpit. With the cursor out, point at a control with the mouse and press your fire button (left mouse button by default) to work it.

If you use head tracking, you can turn on **Detached Interaction Cursor** in **Addon Options > Hatchet Vehicle Framework**. The cursor then moves with the game's Aim inputs, apart from your view. The framework's settings are listed in [Addon Settings]({{ '/getting-started/settings/' | relative_url }}#hatchet-vehicle-framework).

> If the cockpit labels stop appearing, use the **Redraw Interactions** action in the scroll-wheel menu. It rebuilds the interaction display.
{: .note}

### Help Mode {#help-mode}

In a pilot seat, the top left of the screen shows "Press ... For Help" with your Help Mode key.

1. Press **Help Mode** (<kbd>Left Ctrl</kbd>+<kbd>H</kbd> by default).
2. The screen lists your interaction keys and a short start-up hint.
3. The battery switches and both FMS units get a label in the cockpit, so you can find where the start-up begins.
4. Press **Help Mode** again to hide it.
{: .steps}

While Help Mode is on, a **Toggle player body** point appears in front of you. Use it to hide your own body if it blocks your view of the lower console.

Door gunners get their own help overlay with the same key.

## Flight Controls {#flight-controls}

HeliSim has its own binds for the flight controls, in the category **HeliSim Flight Controls**. Set these up before your first flight.

HeliSim has three sets of binds for the cyclic and pedals. You do not select a scheme in a menu. On each axis (pitch, roll, pedals, collective), HeliSim follows the bind you used last, so you can mix schemes: for example a keyboard cyclic with a throttle axis for the collective. It starts on the keyboard when you get in.

<div class="table-wrap" markdown="1">

| Bind | Default | Notes |
|---|---|---|
| **Keyboard Pitch Forward / Backward**, **Keyboard Roll Left / Right** | <kbd>W</kbd> <kbd>S</kbd> <kbd>A</kbd> <kbd>D</kbd> | Keys. A rate command: a tap asks for a slow rate, a hold for a fast one, and on release the aircraft holds its attitude. |
| **HOTAS/Gamepad Pitch Forward / Backward**, **HOTAS/Gamepad Roll Left / Right** | Not bound | A joystick or a gamepad stick. Moves the cyclic directly. |
| **Mouse Pitch Forward / Backward**, **Mouse Roll Left / Right** | Not bound | Flies the cyclic with the mouse, as a rate command: the further you move it, the faster the rate. |
| **Keyboard/Gamepad Pedal Left / Right** | <kbd>Q</kbd> <kbd>E</kbd> | Keys or gamepad buttons. Auto pedal works with these. |
| **HOTAS Pedal Left / Right** | Not bound | Rudder pedals or a twist axis. |
| **Mouse Pedal Left / Right** | Not bound | Pedals on the mouse. |
| **Keyboard Collective Up / Down** | <kbd>Left Shift</kbd> <kbd>Left Ctrl</kbd> | Keys or buttons. The lever moves while held and stays where you leave it. Full travel takes about 4 seconds. |
| **Collective Up / Down** | Not bound | A throttle axis. Sets the lever directly. |
| **Force Trim** | Not bound | For HOTAS and gamepad sticks. Hold to fly to a new attitude, release to trim there. |
| **Force Trim Reset** | Not bound | Puts the trim back to the centre. |
| **Beep Trim Forward / Backward / Left / Right** | Not bound | Moves the trim slowly while held. With a flight director mode on, moves that mode's target instead. |
| **Altitude Hold** | Not bound | Turns the altitude hold on or off. |
| **Hold Modes Off** | Not bound | Turns the altitude hold off. |
| **Parking Brake - Release/Set** | Not bound | Releases or sets the parking brake. |
| **Tail Wheel - Unlock/Lock** | Not bound | Unlocks or locks the tail wheel. |
| **Sticky Control Interrupt** | <kbd>Space</kbd> | Keyboard only, with a sticky setting on: stops the key adding more control while held. |
| **Control Input Visualiser: Toggle** | <kbd>Ctrl</kbd>+<kbd>I</kbd> | An overlay with the stick, pedal and collective positions and the trim. |
| **FD ...** | Not bound | The flight director modes and their targets. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}). |

</div>

> The **Attitude Hold**, **Altitude Beep Up** and **Altitude Beep Down** binds do nothing in the H-60. The attitude hold is always on in flight.
{: .note}

How the aircraft responds to these controls is described in [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}). The settings named below are in [Addon Settings]({{ '/getting-started/settings/' | relative_url }}#helisim).

### Keyboard {#keyboard}

The keyboard works with the default keys.

1. Leave **Keyboard/Gamepad & Mouse Auto Pedal** and **Keyboard & Mouse Auto Taxi** on. Both are on by default.
2. Bind **Parking Brake - Release/Set** and **Tail Wheel - Unlock/Lock**.
3. Bind **Altitude Hold** if you want it.
{: .steps}

You do not need **Force Trim** on the keyboard. The trim follows on its own after you release the keys.

### Mouse {#mouse}

1. Bind mouse movement to **Mouse Pitch Forward**, **Mouse Pitch Backward**, **Mouse Roll Left** and **Mouse Roll Right**.
2. Keep the pedals on the keyboard (<kbd>Q</kbd> and <kbd>E</kbd>), or bind **Mouse Pedal Left** and **Mouse Pedal Right**.
3. Adjust **Mouse Sensitivity** if the aircraft reacts too fast.
{: .steps}

While you hold free look, the mouse does not move the cyclic.

### Gamepad {#gamepad}

1. Bind the stick to **HOTAS/Gamepad Pitch Forward**, **HOTAS/Gamepad Pitch Backward**, **HOTAS/Gamepad Roll Left** and **HOTAS/Gamepad Roll Right**.
2. Bind two buttons to **Keyboard/Gamepad Pedal Left** and **Keyboard/Gamepad Pedal Right**. Auto pedal works with these.
3. Bind the collective to buttons (**Keyboard Collective Up / Down**) or to an axis (**Collective Up / Down**).
4. Bind **Force Trim**.
{: .steps}

A gamepad stick moves the cyclic directly, like a HOTAS stick. It does not use the rate command.

### HOTAS and Pedals {#hotas}

1. Bind the stick to the four **HOTAS/Gamepad Pitch** and **Roll** binds.
2. Bind the pedals to **HOTAS Pedal Left** and **HOTAS Pedal Right**.
3. Bind the collective axis to **Collective Up** and **Collective Down**, not to the keyboard collective binds.
4. Bind **Force Trim**. Bind the four **Beep Trim** binds to a hat switch if you have one.
{: .steps}

Auto pedal is ignored while you use HOTAS pedals. For a stick or pedals with no centring spring, or with force feedback, turn on **Springless Cyclic** or **Springless Pedals**.

> Not sure what your controls are doing? Press <kbd>Ctrl</kbd>+<kbd>I</kbd> for the Control Input Visualiser.
{: .tip}

## H-60 Bindings {#h60}

Only **Help Mode** has a default key. Bind the ones for the seat you fly in.

<div class="table-wrap" markdown="1">

| Bind | Category | What It Does |
|---|---|---|
| **Master Arm** | H-60 Weapons | Toggles between safe and arm. The fire, laser designator and **Next Weapon** keys do nothing until it is set to arm. |
| **Next Weapon**, **Fire Selected Weapon** | H-60 Weapons | Pilot and copilot: select and fire the pilot's weapons. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}). |
| **Fire Laser [TOGGLE]**, **Fire Laser [HOLD]** | H-60 Weapons | The laser designator. See [Laser]({{ '/targeting/laser/' | relative_url }}). |
| **IZLID**, **IZLID [HOLD]** | H-60 Weapons | The IZLID infrared pointer. It does not need Master Arm. |
| **FLIR Slew Up / Down / Left / Right**, **FLIR Slew Aim** | H-60 FLIR | Slew the FLIR from the cockpit. See [FLIR]({{ '/targeting/flir/' | relative_url }}). |
| **FLIR Zoom In / Out** | H-60 FLIR | One zoom step in or out. |
| **Copilot Camera** | H-60 FLIR | Copilot: opens or closes the fullscreen FLIR view. |
| **Slew Cursor Up / Down / Left / Right**, **Cursor Select** | H-60 Multi-Function Display | The MFD cursor. See [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}). |
| **Landing Light Up / Down**, **Search Light Up / Down / Left / Right** | H-60 Cockpit | Turn the landing light and the search light. See [Lighting]({{ '/aircraft/lighting/' | relative_url }}). |
| **Deploy Hook**, **Stow Hook**, **Cable Extend**, **Cable Retract** and the others | H-60 Hoist Operator | The rescue hoist. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}). |

</div>

### Arma Bindings With H-60 Functions {#arma}

| Arma Binding | H-60 Function |
|---|---|
| Turret stabilisation (default <kbd>Ctrl</kbd>+<kbd>T</kbd>) | The FLIR lock key. The mod adds no key of its own for it. |
| Pilot camera view | Pilot: opens and closes the fullscreen FLIR view. |
| Zoom in, zoom out | FLIR zoom in the fullscreen view. |
| Vision mode | Changes the FLIR vision mode. |
| Next weapon, fire | Copilot, in the fullscreen FLIR view: change weapon and fire. |

## Switch Panels and Button Boxes {#switch-panels}

**UH-60 HeliSim Cockpit Controls** has one bind for each position of the start-up controls: both batteries, APU CONT, the fuel pump, the air source, the three generators, the standby instrument, the master ignition, both engine starters, both engine fuel systems, the rotor brake and both power control levers. Examples are **APU CONT - On** and **Engine 1 PCL - Idle**. None is bound by default.

Each bind sets a position. It does not step through positions, so it suits physical toggle switches and detented throttles.

A bind moves the same control you would click, and follows the same rules. If the aircraft does not allow the move, the control stays where it is. The binds work only while you are in an H-60.
