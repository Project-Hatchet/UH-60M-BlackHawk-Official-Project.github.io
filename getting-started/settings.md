---
title: Addon Settings
lead: "Every option the Hatchet H-60 adds to the Arma addon options, and the Hatchet Framework and HeliSim options an H-60 crew should know."
keywords: [settings, cba, addon options, developer mode, flir, hmd, hoist, jvmf, vehicle in vehicle, hatchet, helisim, auto pedal, auto taxi, sticky, springless, mouse sensitivity, environment, vrs]
---

The settings are under **Options > Addon Options**. Three entries in the list matter to an H-60 crew:

| Entry | What It Holds |
|---|---|
| **Hatchet H-60** | The aircraft's own settings |
| **Hatchet Vehicle Framework** | The clickable cockpit |
| **BradMick's HeliSim** | The flight controls and the flight model |

The tabs select client, mission or server settings. Settings marked "same for all players" below take the server's value in multiplayer. A server or a mission can also force the other H-60 and framework settings, as with every CBA setting.

## Hatchet H-60 {#hatchet-h-60}

The settings are in six groups.

### Developer

| Setting | Default | What It Does |
|---|---|---|
| **Developer Mode** | Off | Developer tools, not for normal play: a panel with live HeliSim diagnostics whenever you are in an H-60, script debug messages in chat and the game log, and the **Automatic Engine Startup (DEV)** vehicle action. |

> **Automatic Engine Startup (DEV)** is not a supported way to start the aircraft. Use the [Start-Up]({{ '/flying/startup/' | relative_url }}) procedure.
{: .warning}

### FLIR

<div class="table-wrap" markdown="1">

| Setting | Default | Range | What It Does |
|---|---|---|---|
| **Animate Turret** | On | | Animates the FLIR turret model. Turning it off saves a little performance. Same for all players. |
| **FLIR Aim Slew Block Mouse** | On | | Stops the mouse from moving the cyclic while you slew the FLIR with **FLIR Slew Aim**. Not needed if your **FLIR Slew Aim** key is the same as your ACE interaction key. |
| **Sync Delay** | 0.015 | 0.001 to 0.1 | Delay in seconds between each sync of the camera state between two player pilots. Higher is less network load. Same for all players. |
| **FLIR Aim Slew Speed** | 1 | 0.01 to 100 | Sensitivity when you slew the FLIR with the mouse or the game's Aim inputs. |
| **FLIR Aim Slew Pan Speed** | 1 | 0.01 to 100 | Pan sensitivity for the same inputs. |
| **FLIR Key Slew Speed** | 1 | 0.01 to 100 | Sensitivity when you slew the FLIR with the **FLIR Slew** keybinds. |
| **FLIR Key Slew Pan Speed** | 1 | 0.01 to 100 | Sensitivity of pan against tilt for the keybinds. Use it to adjust diagonal movement. |
| **FLIR Slew Deadzone** | 5 | 0 to 20 | How much mouse slew input counts as deliberate movement, for example to change a vehicle follow into a ground lock. |

</div>

See [FLIR]({{ '/targeting/flir/' | relative_url }}).

### HMD

| Setting | Default | What It Does |
|---|---|---|
| **HMD Default Mode** | Off | The mode the helmet display starts in: Off, Imperial or Metric. |
| **Color** | Green | The colour of the helmet display. |
| **Brightness (%)** | 60% | The brightness of the helmet display. |

> If your **HMD Default Mode** was "Imperial Decluttered" or "Metric Decluttered" before 0.8.0, set it again. Those modes are retired.
{: .note}

See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).

### Hoist

| Setting | Default | What It Does |
|---|---|---|
| **Use Attach Script** | Off | When you are on the hoist hook, switches automatically between walking with the hook attached and sitting in the hook seat, based on height and cable stretch. |

See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).

### JVMF

| Setting | Default | What It Does |
|---|---|---|
| **Enable JVMF Default Messages** | On | Adds example messages that show how the JVMF is used. |

See [JVMF]({{ '/displays/mfd/jvmf/' | relative_url }}).

### Vehicle in Vehicle

| Setting | Default | Range | What It Does |
|---|---|---|---|
| **Maximum Loading Distance** | 15 | 5 to 50 | Cargo must be within this distance to be loaded. Same for all players. |
| **Loading Time Factor** | 1 | 0.1 to 10 | Multiplier for the time it takes to load cargo. The base time is 2 + mass / 100 seconds. Same for all players. |

See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).

## Hatchet Vehicle Framework {#hatchet-vehicle-framework}

These settings belong to the Hatchet Framework. They change how the clickable cockpit behaves. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#cockpit).

<div class="table-wrap" markdown="1">

| Setting | Default | What It Does |
|---|---|---|
| **Label update rates(frames between)** | 5 | How many frames pass between checks of which control you are looking at. 0 to 10. |
| **Enable pointing system(uses remoteCall)** | On | Shows other crew members which control you used. |
| **Detached Interaction Cursor** | Off | For head tracking users. The interaction cursor moves with the game's Aim inputs, apart from your view. |
| **Detached Interaction Cursor Invert Y Axis** | Off | Turn on if you use Invert Y Axis for the mouse. |
| **Detached Cursor Sensitivity** | 2.5 | Speed of the detached cursor. 1 to 10. |
| **Automatically close action menu (experimental)** | Off | Closes the scroll-wheel action menu when you use the scroll wheel on a control. |
| **Cursor Shape** | × | What the interaction cursor looks like. |
| **Cursor Color** | The game's interface text colour | Colour of the interaction cursor. |
| **Label Text** | Interaction Name + Keybinds | What the labels show: No Labels, Interaction Name, or Interaction Name + Keybinds. |
| **Enable debug messages** | Off | Developer output in chat. |

</div>

## BradMick's HeliSim {#helisim}

These settings decide how the flight model answers your controls. There is one flight model for every player. You choose a control scheme with your binds, not here: the keyboard, the HOTAS or gamepad and the mouse each have their own cyclic and pedal binds in **HeliSim Flight Controls**. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#flight-controls).

Except for **Aircraft Environmental Settings** and **Rotor Model**, these are your own settings. A server or a mission cannot force them.

### Control Scheme {#control-scheme}

| You Fly With | Settings to Check |
|---|---|
| Keyboard | **Keyboard/Gamepad & Mouse Auto Pedal** and **Keyboard & Mouse Auto Taxi**. Both are on by default. |
| Mouse | The same two, and **Mouse Sensitivity**. |
| Gamepad | **Keyboard/Gamepad & Mouse Auto Pedal**, which works the pedals when they are on buttons. |
| Joystick, throttle and pedals | None needed. Auto pedal is ignored while the HOTAS pedal binds are in use. |
| Springless or force feedback stick or pedals | **Springless Cyclic** and **Springless Pedals**. |

### Controls

| Setting | Default | What It Does |
|---|---|---|
| **Cyclic Center Trim Mode** | Off | After you trim, the cyclic is locked out until you bring the stick back to the centre. |
| **Pedal Center Trim Mode** | Off | The same, for the pedals. |
| **Springless Cyclic** | Off | Turns cyclic force trim off. For force feedback sticks and sticks with no spring. |
| **Springless Pedals** | Off | Turns pedal force trim off. For force feedback pedals and pedals with no spring. This also turns the heading hold off. |
| **Mouse Sensitivity** | 1.0 | Sensitivity of the **Mouse Pitch**, **Mouse Roll** and **Mouse Pedal** binds. 0.1 to 1.0. |

### Keyboard

<div class="table-wrap" markdown="1">

| Setting | Default | What It Does |
|---|---|---|
| **Keyboard Sticky Pitch** | Off | Keyboard only. The key adds control position while held, in place of the rate command on this axis. |
| **Keyboard Sticky Roll** | Off | The same, for roll. |
| **Keyboard/Gamepad Sticky Yaw** | Off | The same, for pedal keys or buttons. |
| **Keyboard/Gamepad & Mouse Auto Pedal** | On | HeliSim works the pedals for you. Ignored while HOTAS pedals are in use. Does not work with **Keyboard/Gamepad Sticky Yaw**. |
| **Keyboard & Mouse Auto Taxi** | On | On the wheels, the pitch keys or the mouse hold a taxi speed of 6 kt forward or backward, and stop the aircraft when released. Does not work with **Keyboard Sticky Pitch**. |

</div>

Turning **Auto Pedal** on turns **Sticky Yaw** off, and the other way round. The same goes for **Auto Taxi** and **Sticky Pitch**.

### Flight Model {#flight-model}

| Setting | Default | What It Does |
|---|---|---|
| **Aircraft Environmental Settings** | Europe - Summer | The base altitude and temperature the aircraft flies in. Same for all players: every aircraft in the mission uses the server's selection. |
| **Rotor Model** | Simple | Leave it on Simple. The other entry, **BET [INOP]**, does not work. |

The environment selections are:

| Selection | Base Altitude | Temperature |
|---|---|---|
| Standard Day | Sea level | 15 °C |
| Europe - Summer | 800 ft | 18 °C |
| Europe - Winter | 800 ft | -3 °C |
| Middle East - Summer | 1,800 ft | 31 °C |
| Middle East - Winter | 1,800 ft | 14 °C |
| Central Asia - Summer | 5,000 ft | 22 °C |
| Central Asia - Winter | 5,000 ft | -4 °C |
| Asia - Summer | 3,100 ft | 21 °C |
| Asia - Winter | 3,100 ft | -2 °C |

A higher or hotter selection leaves less torque to spare. See [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}).

### Display

| Setting | Default | What It Does |
|---|---|---|
| **Enable VRS Warning** | Off | Shows a message when you are entering vortex ring state. |
| **Control Input Visualiser: Colour Scheme** | Default (Green / Orange / Red) | Colours of the control input overlay. The others are NVG, Monochrome, Amber, Blue Force and High Contrast. |

### Testing

The **Testing** group is for flight model testing: **Fixed Test Gross Weight**, **Test Gross Weight (lbs)**, **Disable Wind**, **Enable FM Debugging**, **Enable Systems Debugging**, **Enable Engine Display**, **Enable Forces Readout** and **Enable Flight Log**. Leave them off for normal flying.

## For Mission Makers

The internal names of the H-60 settings, for forcing them from a mission or a server, are in [For Mission Makers]({{ '/mission/editor/' | relative_url }}).
