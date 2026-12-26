---
title: HeliSim Flight Model
lead: "How the H-60 flies on HeliSim in 0.8.0: performance, weight and environment, the keyboard and mouse helpers, pedals, the stabilator, ground handling, vortex ring state and autorotation."
keywords: [HeliSim, flight model, torque, performance, weight, environment, rate command, auto pedal, auto taxi, pedals, stabilator, parking brake, tail wheel lock, taxi, vortex ring state, VRS, autorotation, SFM+, Simple Flight Model Plus, Advanced Flight Model]
---

## HeliSim

From 0.8.0 the H-60 flies on **BradMick's HeliSim**. It is a separate mod, **HeliSim Core 1.6.1 or later**, and it must be loaded with the Hatchet H-60. See [Installation]({{ '/getting-started/installation/' | relative_url }}).

HeliSim runs the engines, the rotor, the flight controls, the wheels and the flight model itself. The H-60 gives HeliSim its own aircraft data: weights, rotors, engines, transmission, fuel, hydraulics and the electrical system.

- Arma's Advanced and Standard flight models are no longer used.
- The old Simple Flight Model Plus (SFM+) is gone.
- The flight controls have their own keybinds and their own settings, both from HeliSim.

> Set up your controls before your first flight. The keybinds and control schemes are in [Controls]({{ '/getting-started/controls/' | relative_url }}), and the HeliSim options are in [Settings]({{ '/getting-started/settings/' | relative_url }}).
{: .note}

This page describes how the aircraft behaves. The trim, the stability augmentation, the holds and the flight director are in [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

## Limits {#limits}

The engine, rotor and torque limits are listed in [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}). The ones you fly by:

| Limit | Value |
| --- | --- |
| Torque, both engines, below 80 kt | 120%. More than 10 seconds above it damages the drive train. |
| Torque, both engines, above 80 kt | 100%. More than 10 seconds above it damages the drive train. |
| Torque, one engine | 135%. More than 10 seconds above it damages the drive train. |
| Torque, any time | Above 144% the damage starts at once. |
| Rotor speed, an engine running | The LOW ROTOR RPM lamp lights below 95% Nr. |
| Rotor speed, engines off | The LOW ROTOR RPM lamp lights below 90% Nr. |

Damage to the drive train does not stay where it is. A damaged transmission or engine gets worse on its own while it turns. See [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}).

## Performance Simulation

The flight model is fitted to UH-60A flight test data at 18,000 lb.

- **A heavier aircraft needs more torque.** At sea level on a 15 °C day, a hover out of ground effect takes about 81% torque at 18,000 lb and about 105% at 22,000 lb.
- **Thin or hot air needs more torque.** The same aircraft at a high landing zone or on a hot day needs more collective for the same lift.
- **The engines give less power when it is high or hot.** When the engines cannot give the power you ask for, the rotor slows down (droops) and the aircraft loses lift.
- **Torque falls as you gain speed.** At 18,000 lb, level flight takes the least torque at about 60 to 80 kt, a little over half of the hover torque. Faster than that, the torque rises again.
- **Ground effect** lowers the torque needed close to the ground.

To recover from a drooping rotor, **lower the collective**. Nr can take several seconds to come back. Close to the ground there may not be enough height for it.

## Weight

| Item | Weight |
| --- | --- |
| Empty aircraft | About 13,000 lb |
| Maximum gross weight | 22,000 lb |
| Each main fuel tank, full | About 1,200 lb |
| Extended range fuel tank (ERFS), full | About 1,340 lb of fuel |
| Pilot, copilot or door gunner | 220 lb each |
| Passenger | 330 lb each |

HeliSim adds up the weight of everything on board: the crew and passengers, the fuel, the fitted equipment (such as the ESSS, the ERFS, the hoist, the FLIR, the door guns and the cabin seats), the stores on the pylons and the rounds left in the guns. The weight changes as you burn fuel, fire weapons and load or unload people. The balance of the aircraft changes with it.

## Environment Simulation

The environment sets the base altitude and temperature the aircraft flies in. It is a server setting, **Aircraft Environmental Settings**, so every aircraft in a mission is in the same environment. See [Settings]({{ '/getting-started/settings/' | relative_url }}).

| Environment | Base Altitude | Temperature |
| --- | --- | --- |
| Standard Day | Sea level | 15 °C |
| Europe - Summer (default) | 800 ft | 18 °C |
| Europe - Winter | 800 ft | -3 °C |
| Middle East - Summer | 1,800 ft | 31 °C |
| Middle East - Winter | 1,800 ft | 14 °C |
| Central Asia - Summer | 5,000 ft | 22 °C |
| Central Asia - Winter | 5,000 ft | -4 °C |
| Asia - Summer | 3,100 ft | 21 °C |
| Asia - Winter | 3,100 ft | -2 °C |

Wind from the mission weather is included.

**The aircraft is slower at altitude.** At maximum range torque on a 20 °C day it flies about 140 kt at sea level, 136 kt at 4,000 ft and 130 kt at 8,000 ft.

## Flying with Keyboard and Mouse {#keyboard-and-mouse}

### Cyclic: Rate Command {#rate-command}

With the keyboard or the mouse you do not move the stick directly. You ask for a **rate**, and HeliSim moves the stick to give it.

- **Tap a key** (under about 0.15 seconds): a slow rate, for small corrections.
- **Hold a key**: a fast rate. Up to 60 degrees per second in pitch and 120 degrees per second in roll.
- **Mouse**: the further you move it, the faster the rate. While you hold free look, the mouse does not move the cyclic.
- **Release**: the aircraft stops rotating and **holds the attitude it has**.

So to fly forward, hold <kbd>W</kbd> until the nose is where you want it, then let go. The aircraft keeps that nose-down attitude until you change it. To stop, pull the nose back up with <kbd>S</kbd> and let go again.

You do not need the **Force Trim** keybind on the keyboard or mouse. The trim follows on its own after you release the controls.

With a **Sticky** setting on, that axis works the old way: the key moves the stick while held and the stick stays there. Hold **Sticky Control Interrupt** (<kbd>Space</kbd>) to stop it adding up. **Force Trim Reset** puts everything back to the center.

A gamepad stick moves the cyclic directly, like a HOTAS stick. It does not use the rate command.

### Collective

- **Keyboard Collective Up** and **Keyboard Collective Down** move the lever while held. Full travel takes about 4 seconds. The lever stays where you leave it.
- A collective axis sets the lever directly.

### Pedals: Auto Pedal {#auto-pedal}

With the **Keyboard/Gamepad & Mouse Auto Pedal** setting on (the default), HeliSim works the pedals like a pilot's feet:

| Where You Are | What Auto Pedal Does |
| --- | --- |
| On the wheels | Holds the heading, so the aircraft rolls straight. On a takeoff or landing roll above 10 kt it keeps the nose on the direction of travel. |
| Hover (under 10 kt forward) | Holds the heading, also while you raise or lower the collective. |
| Above 10 kt forward, but still under 50 ft or 50 kt | Keeps the nose on the direction of travel over the ground. |
| Above 50 ft and 50 kt ground speed | Keeps the trim ball centered. |

You can still use the pedal keys:

- In the air, a tap turns the nose slowly and a hold turns it faster.
- In the hover, when you release the key the turn stops and the new heading is held.
- On the wheels, a held pedal key gives one steady turn of 20 degrees per second.

Auto pedal is ignored while you use HOTAS pedals. It does not work together with **Keyboard/Gamepad Sticky Yaw**: turning one on turns the other off.

If you turn auto pedal off, a pedal key is full pedal while it is held, and nothing holds the pedal position the aircraft needs. Turn on **Keyboard/Gamepad Sticky Yaw** to set a pedal position with the keys. See [Pedals](#pedals) below.

> Not sure what your controls are doing? Press <kbd>Ctrl</kbd> + <kbd>I</kbd> (**Control Input Visualiser: Toggle**). It shows the stick, pedal and collective positions and the trim.
{: .tip}

## Flying with a Stick and Pedals

A HOTAS or gamepad stick moves the cyclic directly. Each axis (pitch, roll, pedals, collective) follows the control you used last on it, so you can mix schemes, for example a keyboard cyclic with a throttle axis for the collective.

On top of your inputs HeliSim adds stability augmentation, an attitude hold and a heading hold. They are described, with the trim, in [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

## Pedals {#pedals}

The flight controls are mixed the way the UH-60's mixing unit mixes them. When you raise the collective, some forward cyclic, some left cyclic and some tail rotor pitch come in on their own. The tail rotor part is at half strength, so the pilot flies the other half.

If you fly the pedals yourself:

- On the ground with the collective down, **centered pedals** hold the nose straight.
- **Pulling collective needs left pedal.** Lowering it needs right pedal.
- The **hover takes about a third left pedal**.
- As you speed up you need less left pedal. The pedals are **neutral at about 90 kt**.
- Faster than 90 kt takes more left pedal again.

With auto pedal on, HeliSim does all of this for you.

## Takeoff to a Hover

1. Finish the [Start-Up]({{ '/flying/startup/' | relative_url }}).
2. Leave the cyclic alone and raise the collective slowly.
3. Add left pedal as the collective comes up (auto pedal does this for you).
4. Once you are off the ground, hold the aircraft still with small cyclic inputs.
{: .steps}

A steady hover sits **left side low, about 2.4 degrees**. This is normal. If you hold the aircraft level instead, it drifts sideways.

Hover torque rises quickly with weight: a heavy aircraft, a hot day or a high landing zone can leave little torque to spare.

## Forward Flight

- Lower the nose and add collective to accelerate. Raise the nose and lower the collective to slow down.
- **Torque depends on weight and air density.** A heavier aircraft, or the same aircraft in thin or hot air, needs more torque for the same speed.
- **With the ball centered the nose does not always point where you are going.** At 40 kt the aircraft flies with about 21 degrees of sideslip, and at 70 kt about 2.5 degrees. From 90 kt up it is within a degree of straight. Use the pedals to center the trim ball, not to line the nose up.

## Stabilator {#stabilator}

The stabilator is the large moving tail surface. It is automatic and follows airspeed:

- Below about 40 kt it is fully down (40 degrees trailing edge down).
- It rises as you speed up: about 20 degrees at 80 kt and 10 degrees at 100 kt.
- From 150 kt it is level.

The stabilator needs DC power to move. If the stabilator is damaged you get the `STAB DEGRADED`{: .mpd} advisory first. With heavy damage you get the `STAB MANUAL MODE`{: .mpd} caution: the stabilator stops moving and stays where it was.

> The manual stabilator slew is not implemented yet in 0.8.0. There is no way to move the stabilator by hand.
{: .note}

## Landing

1. Slow down early. Raise the nose a little and lower the collective, then let the aircraft settle into a hover.
2. Add collective to stop the descent, and left pedal with it.
3. Lower the collective slowly until the wheels take the weight.
{: .steps}

## Vortex Ring State (VRS) {#vortex-ring-state}

> Do not descend fast at low airspeed. A descent of more than about 2,000 ft/min below about 24 kt puts the aircraft into vortex ring state: the camera starts to shake and it gets worse as the descent gets faster.
{: .warning}

To recover, lower the nose to gain airspeed.

Turn on the **Enable VRS Warning** setting to get a message when it starts.

## Wheels and Ground Handling {#wheels}

The wheels are HeliSim's: two main wheels with brakes and a tail wheel that can swivel. The aircraft taxis on the push of the rotor.

### Parking Brake {#parking-brake}

- The parking brake is **set when the aircraft spawns**.
- Use the **Parking Brake** handle in the cockpit, or the **Parking Brake - Release/Set** keybind. Only the pilot and the copilot can use it.
- While it is set, the `PARKING BRAKE ON`{: .mpd} advisory shows on the EICAS.
- It holds the aircraft on a slope.
- The parking brake is the only wheel brake.

> Toe brakes are not implemented yet in 0.8.0.
{: .note}

> Changed in 0.8.0: the old H-60 parking brake keybind is gone. Bind HeliSim's **Parking Brake - Release/Set** instead. It is in the game's controls menu under **HeliSim Flight Controls** and has no default key.
{: .note}

### Tail Wheel Lock {#tail-wheel-lock}

- The tail wheel is **locked when the aircraft spawns**.
- Use the **Tail Wheel - Unlock/Lock** keybind (group **HeliSim Flight Controls**, no default key). Only the pilot and the copilot can use it.
- Locked, the tail wheel is pinned straight once it swings back near the center, and it resists a turn.
- Unlocked, the tail wheel swivels freely and the aircraft turns easily.

> The tail wheel lock switch in the cockpit and its indication are not implemented yet in 0.8.0. The keybind is the only way to move the lock.
{: .note}

### Taxi with Keyboard or Mouse (Auto Taxi) {#auto-taxi}

With the **Keyboard & Mouse Auto Taxi** setting on (the default), the pitch keys do not move the cyclic while you are on the wheels. They ask for a taxi speed. Auto taxi does not work together with **Keyboard Sticky Pitch**: turning one on turns the other off.

1. Release the parking brake.
2. Unlock the tail wheel if you need to turn.
3. Keep the collective low.
4. Hold <kbd>W</kbd>: the aircraft rolls forward and holds **6 kt**.
5. Hold <kbd>S</kbd>: it rolls backward at 6 kt.
6. Release the key: the aircraft comes to a stop.
7. Hold <kbd>Q</kbd> or <kbd>E</kbd> to turn at a steady 20 degrees per second. Release, and the turn stops and the heading is held.
8. When you are parked, set the parking brake and lock the tail wheel.
{: .steps}

With the parking brake set and the collective low, the pitch keys do nothing on the ground.

### Rolling Takeoff with the Keyboard

1. Release the parking brake.
2. Raise the collective. Once torque passes about 40%, auto taxi changes from taxi to takeoff.
3. Hold <kbd>W</kbd>. Once the tail is up, the nose is held 1.5 degrees nose low.
4. Keep adding collective and keep holding <kbd>W</kbd> through lift-off. By 50 ft the key is back to normal rate command.
{: .steps}

### Taxi with a Stick and Pedals

1. Release the parking brake and unlock the tail wheel.
2. Raise the collective a little and ease the stick forward. The rotor pushes the aircraft along.
3. Steer with the pedals.
4. To stop, ease the stick back and lower the collective, then set the parking brake.
{: .steps}

## Autorotation {#autorotation}

With both engines out, the air flowing up through the rotor keeps it turning as long as the aircraft descends with the collective low. HeliSim models this.

- **Lower the collective at once** when the engines stop. With the collective held up and no engine power the rotor slows down quickly.
- **Keep forward speed.** Around 70 to 80 kt is a good speed to hold.
- **Control Nr with the collective.** With the collective fully down at speed, Nr keeps rising past 100%. Raise the collective a little to hold it near 100%. Lowering the collective raises Nr, raising it lowers Nr.
- **Expect a steep descent**, in the order of 3,000 ft/min or more for a loaded aircraft.
- **Near the ground**, raise the nose to slow down, level the aircraft, and use the collective to cushion the landing. The collective only works for as long as the rotor still has speed.

The hydraulic pumps keep working down to 45% Nr, so the flight controls work through an autorotation. The main generators drop off line below 85% Nr. The full procedure is in [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}#dual-engine-failure).

## Differences from the Old Flight Model

If you flew the H-60 before 0.8.0:

| Before 0.8.0 | From 0.8.0 |
| --- | --- |
| Arma's Advanced or Standard flight model, or the Simple Flight Model Plus (SFM+) | HeliSim only. SFM+ is removed. |
| Arma's helicopter keybinds | HeliSim's own keybinds, group **HeliSim Flight Controls** |
| Keys move the stick directly | Keys and mouse ask for a rate, and the aircraft holds its attitude on release |
| H-60 parking brake keybind | HeliSim's **Parking Brake - Release/Set** and **Tail Wheel - Unlock/Lock** keybinds |
| Flight director flown by the mod | Flight director flown by HeliSim. The modes behave differently. |
| **Simple Startup** setting and an automatic start action | Removed. The aircraft is started with the cockpit switches. |

## More

- [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}): trim, stability augmentation, the holds and the flight director.
- [Start-Up]({{ '/flying/startup/' | relative_url }}): getting the engines and rotor running.
- [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}): what the cautions and advisories mean.
