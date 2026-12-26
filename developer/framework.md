---
title: Framework Documentation
lead: "How the Hatchet Framework binds scripts and clickable controls to a vehicle, and how the H-60 uses it."
keywords: [Hatchet Framework, interaction, modules, hct, cockpit, config, developers, HeliSim, scriptedInteract, Help Mode]
---

This page is for mod developers. It describes the Hatchet Framework as the Hatchet H-60 0.8.0 uses it, checked against framework version 0.3.4.

The Hatchet Framework is a separate mod. It is a vehicle scripting framework for Arma 3 with two parts:

- **Modules**: scripts bound to a vehicle and a seat by config.
- **Interaction**: clickable buttons, switches, levers and knobs, defined by config.

The framework's prefix is `hct`. Its addons are `hct_main`, `hct_core`, `hct_interaction` and `hct_util`. The old `vxf` and `vtx` names are gone.

## Vehicle and Seat Config

All configuration is in subclasses of the vehicle's `CfgVehicles` class. There is one class name per kind of seat.

| Class | Applies To |
|---|---|
| `hct_driver` | The driver or pilot. |
| `hct_copilot` | The turret that has `isCopilot = 1`. |
| `hct_turret_N` | The turret with index `N`, for example `hct_turret_12`. Also works for fire-from-vehicle seats. |
| `hct_gunner` | The vehicle's gunner. |
| `hct_cargo` | Passengers in cargo seats. |
| `hct` | Everyone, when nothing more specific exists. |

When a player gets in or changes seat, the framework looks for these classes in the order of the table. It uses the **first one that exists** and only that one. A pilot with an `hct_driver` class gets nothing from `hct`.

```cpp
class myMod_myVehicle {
  class hct_driver {
    projectPrefix = "myMod";
    class modules {
      class driverOnlyModule {};
      class moduleForEveryone {};
    };
    class interaction {
      // interaction points for the pilot
    };
  };
  class hct {
    projectPrefix = "myMod";
    class modules {
      class moduleForEveryone {};
    };
  };
};
```

## Modules

A module is a set of functions that the framework runs while the player is in the vehicle. You do not add event handlers or track the vehicle yourself.

```cpp
class hct_driver {
  projectPrefix = "myMod";
  class modules {
    class fuel {
      startOnEnter = 1;
      setup     = "myMod_fuel_fnc_setup";
      perFrame  = "myMod_fuel_fnc_perFrame";
      perSecond = "myMod_fuel_fnc_perSecond";
      perFixed  = "myMod_fuel_fnc_perFixed";
      Draw3D    = "myMod_fuel_fnc_Draw3D";
      shutDown  = "myMod_fuel_fnc_shutDown";
    };
  };
};
```

Each entry is the **name of a function** in the mission namespace.

| Entry | When It Runs | Arguments |
|---|---|---|
| `startOnEnter` | `1` starts the module when the player enters the seat. | |
| `setup` | When the module starts. If it returns `false`, the module does not start. | `[vehicle]` on entry. `[vehicle, parameters]` when started by script. |
| `perFrame` | Every simulation frame. Not while the game is paused. | `[vehicle, secondsSinceLastFrame]` |
| `perSecond` | About once per second, in scheduled code. | `[vehicle]` |
| `perFixed` | From a fixed-interval handler, in scheduled code. Do not rely on its exact timing. | `[vehicle]` |
| `Draw3D` | Every drawn frame, in first-person view. | `[vehicle]` |
| `shutDown` | When the player leaves the vehicle or dies, for each running module. | `[vehicle]` |

Use `perFrame` and `Draw3D` with care. They cost performance on every frame. Put slow-changing work in `perSecond`.

### Default Function Names

Any entry you leave out is filled in by name. The framework looks for `<projectPrefix>_<moduleName>_fnc_<entry>` and uses it if the function exists. With `projectPrefix = "myMod"`, a module `class fuel {};` uses `myMod_fuel_fnc_setup`, `myMod_fuel_fnc_perFrame` and so on. A function that does not exist is skipped.

The H-60 sets `projectPrefix = "hct_h60"`. Its module `flir` therefore runs `hct_h60_flir_fnc_setup`, `hct_h60_flir_fnc_perFrame`, `hct_h60_flir_fnc_perSecond` and `hct_h60_flir_fnc_shutDown`.

### Script Functions

| Function | Use |
|---|---|
| `[vehicle, "module", parameters] call hct_core_fnc_start` | Starts a module that is loaded but not running. Calls its `setup`. |
| `[vehicle, "module"] call hct_core_fnc_hasModule` | True if the player's current seat config has that module. An optional third argument is a classname the vehicle must be a kind of. |
| `hct_vehicle` | The framework vehicle the player is in. `nil` outside one. |
| `hct_player` | The unit the player controls. |
| `"hct_unPause"` | Local CBA event, raised when the game comes back from a pause. |

## Interaction

The `interaction` class holds the clickable points of a seat. Classes can be nested. A class with no position is a group.

Players press **Interact** on buttons and use **Previous Setting** and **Next Setting** on switches, levers and knobs. These are user actions of the framework, in the controls group **Hatchet Interaction Framework**. The player side is on the [Controls]({{ '/getting-started/controls/' | relative_url }}) page.

### Groups and Conditions

```cpp
class interaction {
  class whileEngineOn {
    condition = "isEngineOn _this";
    class myButton {
      // ...
    };
  };
};
```

`condition` gets the vehicle as `_this`. While it is false, the class and everything inside it are skipped: no label is drawn and nothing can be used. This also saves performance.

The points are checked in config order, and **the first point under the cursor wins**. The order of the list therefore matters when points overlap.

### Common Fields

Every point has these.

| Field | Meaning |
|---|---|
| `positionType` | `"static"`: `position` is a memory point, read once. `"anim"`: `position` is a memory point, read again each time, for points that move with an animation. `"coordinates"`: `position[]` is a model-space position `{x, y, z}`. |
| `position` | The memory point name, or the coordinate array. |
| `label` | Text shown on the point. |
| `radius` | How large the point is. |
| `clickSound` | Optional. A `CfgSounds` class played when the control is used. The framework ships `hct_Switch_Sound`, `hct_Switch_Sound_1` to `hct_Switch_Sound_5`, `hct_HeavySwitch_Sound` and `hct_dial_sound`. |
| `interactionCondition` | Optional. If it returns false, the point is still shown but using it does nothing. For a button, `_this` is the vehicle. For a lever, `_this` is an array whose first element is the vehicle. |

### Buttons

```cpp
class aSimpleButton {
  positionType = "static";
  position = "B_MFD3_1";
  label = "btn";
  radius = 0.015;
  clickSound = "hct_Switch_Sound";
  interactionCondition = "damage _this < 0.5";
  buttonDown = "systemChat 'button down'";
  buttonHold = "systemChat str time";
  buttonUp = "systemChat 'button up'";
};
```

| Field | When It Runs | Arguments |
|---|---|---|
| `buttonDown` | When Interact is pressed. | `[vehicle]` |
| `buttonHold` | Every frame while Interact is held. | `[vehicle, frameTime]` |
| `buttonUp` | When Interact is released. | `[vehicle]` |

All three are optional. A point needs at least one of them to be a button.

### Levers and Switches

A lever moves between fixed positions.

```cpp
class b_engpowercont1 {
  positionType = "anim";
  position = "b_engpowercont1";
  label = "ENG POWER CONT 1";
  radius = 0.035;

  animation = "Lever_engpower1";
  animStates[] = {0, 0.23, 0.85};
  animLabels[] = {"OFF", "IDLE", "FLY"};
  animSpeed = 0.5;
  animStart = "hint 'starting'";
  animEnd = "hint 'stopping'";
};
```

| Field | Meaning |
|---|---|
| `animation` | The animation source to move. The framework uses `animateSource`. |
| `animStates[]` | The phase of each position. |
| `animLabels[]` | The name of each position, in the same order. Shown to the player. |
| `animSpeed` | The speed passed to `animateSource`. `0` moves instantly. |
| `looping` | `1` lets the lever wrap from the last position to the first and back. |
| `animStart` | Runs when a move starts, before the animation. |
| `animEnd` | Runs when the animation arrives at the target, or after 3 seconds. |

`animStart` and `animEnd` both get `[vehicle, animation, targetLabel, targetPhase]`.

A point can be a lever and a button at the same time: Interact presses it, and the setting keys move it.

### Knobs

A knob moves smoothly between two limits.

```cpp
class Knob_LightUpperConsole {
  positionType = "static";
  position = "knob_lights_uprcsl";
  label = "Upper Console Light";
  radius = 0.025;

  animation = "Knob_LightUpperConsole";
  animLimits[] = {0, 1};
  scrollIncrement = 0.2;
  dragRange = 0.5;
  animSpeed = 1;
  looping = 0;
  dragStart = "hint 'starting'";
  dragging = "hint 'dragging'";
  dragStop = "hint 'stopping'";

  animationH = "SearchLight_Turn";
  animLimitsH[] = {0, 1};
};
```

| Field | Meaning |
|---|---|
| `animLimits[]` | Start and end phase. |
| `scrollIncrement` | How far one press of a setting key turns the knob. |
| `dragRange` | How far the view must move for the full range while Interact is held. Must be above 0 for the point to be a knob. |
| `animSpeed` | Animation speed for setting-key steps. `0` is instant. |
| `dragStart`, `dragging`, `dragStop` | Run when a turn starts, while it goes on, and when it ends. The first argument is always the vehicle. Read the phase from the vehicle: the other arguments are not the same for a drag and for a setting-key step. |
| `animationH`, `animLimitsH[]` | Optional second animation, turned by dragging sideways. |
| `buttonUp` | Optional. Runs on a short click of Interact (under 0.25 s), for push knobs. |

A knob cannot also be a lever or a normal button. `buttonDown` and `buttonHold` are replaced by the drag handling.

### Using a Control from a Script

```sqf
// press and release a button
[_vehicle, ["myGroup", "myButton"]] call hct_interaction_fnc_scriptedInteract;

// move a lever to a labelled position
[_vehicle, ["myGroup", "myLever"], "IDLE"] call hct_interaction_fnc_scriptedInteract;
```

The second argument is the class path under `interaction`. In the H-60, the No. 1 battery switch is `["startUp", "b_batt1"]`. The call goes through the same condition, sound, animation and callbacks as a player's input. It works on the seat config of the local player.

## How the H-60 Uses the Framework

The H-60 splits its framework config over several addons.

| Addon | What It Holds |
|---|---|
| `h60_config` | The seats of the base class `hct_H60_base`: `hct_driver`, `hct_copilot` and `hct_cargo`, with `projectPrefix = "hct_h60"` and the module list. |
| `h60_hatchet` | The cockpit. Every interaction point of the base aircraft, for the pilot seats and the cabin, in `components/`. Each point calls the owning system's function by name. |
| `h60_mfd`, `h60_cas`, `h60_fms`, `h60_anvishud`, `h60_misc` | Add their own points to the same lists. They require `hct_h60_hatchet`, so the cockpit's points come first. |
| Variant addons | May add seat classes of their own, for example `hct_turret_12` on the MH-60M. |

Both pilot seats use the same module list and the same points. Rules for the mod:

1. A new switch goes in `h60_hatchet/components/`.
2. Systems extend `hct_H60_base`, never a variant.
3. Load order also orders the `modules` and `interaction` lists. Check the effect before you add a `requiredAddons` entry.

### Help Mode

Help Mode is the H-60's own feature, not the framework's. The `ui` module is started by the aircraft's HUD resource, not by `startOnEnter`. The user action **Help Mode** toggles the global `hct_h60_ui_helpEnabled`. Use it as a `condition` for points that should only exist while help is on:

```cpp
class help {
  condition = "hct_h60_ui_helpEnabled";
  class b_hidePlayer { /* ... */ };
};
```

### HeliSim Controls

The start-up switches, the power control levers and the rotor brake are HeliSim controls. They follow one rule: **the framework is the only thing that moves the control, and HeliSim is the only state.**

| Piece | Job |
|---|---|
| The interaction point in `h60_hatchet` | Animates the control and calls the mod. |
| `hct_h60_helisim_fnc_cockpitAllowed` | The point's `interactionCondition`. Asks HeliSim if the move is allowed, from this seat. If not, the control does not move. |
| `hct_h60_helisim_fnc_cockpitInteract` | The point's `animStart` (or `buttonUp`). Tells HeliSim the new position, on the machine that owns the aircraft. |
| `hct_h60_helisim_fnc_cockpitBind` | Keybinds and linked controls. Finds the point and runs `hct_interaction_fnc_scriptedInteract`, so a keybind takes the same path as a click. |

A HeliSim control's point looks like this:

```cpp
animLabels[] = {"OFF", "APU BOOST"};
animStart = "[(_this # 0), '<controlName>', (_this # 2)] call hct_h60_helisim_fnc_cockpitInteract";
interactionCondition = "[_this, '<controlName>'] call hct_h60_helisim_fnc_cockpitAllowed";
```

Rules:

- The labels in `animLabels[]` are the HeliSim position names, apart from case and spaces.
- Tell HeliSim in `animStart`, not in `animEnd`. `animEnd` fires late.
- Do not call `animateSource` on a HeliSim control from the mod.
- A keybind or script goes through `cockpitBind`, not straight to HeliSim.
- A class that inherits from a HeliSim switch inherits its `animStart` and `interactionCondition`. If the child is not a HeliSim control, blank both.

The power control levers also set `animSpeedCode`, which gives the speed of each move so that the lever travels in the time HeliSim takes. A framework version that does not read `animSpeedCode` uses `animSpeed`.

The flight director buttons and knobs are not HeliSim controls. Each one sends a flight director input through `hct_h60_helisim_fnc_fmcInput`, the same action a keybind sends. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

### Old Names

Old `vtx_*` function names still point at the new `hct_*` functions through the mod's compatibility addon. New code uses the `hct` names only. See [Compatibility]({{ '/mission/compatibility/' | relative_url }}#old-vtx-names).
