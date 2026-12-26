---
title: Flight Control Modes
lead: "Stability augmentation, trim, the attitude, heading and altitude holds, and the coupled flight director modes of the H-60 in 0.8.0: what each one holds, how to engage it, and what is not implemented yet."
keywords: [flight director, autopilot, AFCS, AUTO FLIGHT CONTROL, SAS, trim, force trim, beep trim, FPS, attitude hold, heading hold, altitude hold, turn coordination, RALT, ALT, ALTP, IAS, HDG, FMS, HVR, hover hold, stabilator, coupled]
seats: [PLT, CPLT]
---

## Automatic Flight Control System

From 0.8.0 the automatic flight control system (AFCS) is flown by BradMick's HeliSim. It gives the aircraft stability augmentation, trim, three holds and the coupled flight director.

Every function on this page needs **DC power** and **No.2 hydraulic pressure**. Both come up during the [Start-Up]({{ '/flying/startup/' | relative_url }}), once the rotor is turning. If either is lost in flight, the functions stop and every flight director mode drops.

| Function | In 0.8.0 | Control |
| --- | --- | --- |
| Stability augmentation (SAS) | Always on. Damps the aircraft's rotation in pitch, roll and yaw. | None |
| Trim | Always on. | **Force Trim**, **Force Trim Reset** and **Beep Trim** keybinds |
| Attitude hold | Always on in flight. Holds the pitch and roll attitude. It does not hold airspeed. | Automatic |
| Heading hold and turn coordination | On with real pedals. Off with auto pedal or the **Springless Pedals** setting. | Automatic |
| Altitude hold | Holds radar or barometric altitude. | **Altitude Hold** keybind |
| Flight director | Coupled altitude, airspeed, heading, navigation and hover modes. | Flight Director Panel, or the **FD** keybinds |
| Stabilator | Automatic, by airspeed. | None |

The keybinds are in the game's controls menu under **HeliSim Flight Controls**. See [Controls]({{ '/getting-started/controls/' | relative_url }}).

### AUTO FLIGHT CONTROL Panel {#auto-flight-control-panel}

On the real aircraft this panel switches the two SAS channels, the trim, the flight path stabilization (FPS) and the boost on and off. The stabilator panel gives manual control of the stabilator.

> The AUTO FLIGHT CONTROL panel switches (`SAS 1`{: .vab}, `SAS 2`{: .vab}, `TRIM`{: .vab}, `FPS`{: .vab}, `BOOST`{: .vab}) and the stabilator controls are not implemented yet in 0.8.0. They cannot be operated. The functions behind them run on their own, as the table above says.
{: .note}

## Force Trim {#force-trim}

The trim sets the control position the aircraft returns to when you let the controls go.

1. Hold **Force Trim**. The holds let go.
2. Fly the aircraft to the attitude you want.
3. Release **Force Trim**. The stick and pedal positions become the new trim, and the holds take the new attitude and heading.
{: .steps}

**Force Trim Reset** puts the trim back to the center.

**Beep Trim Forward**, **Backward**, **Left** and **Right** move the trim slowly while held, about 1 degree of attitude per second. Beep trim needs DC power. It does nothing on a keyboard or mouse axis, or with **Springless Cyclic**.

On the ground the trim returns to the center.

With the keyboard or the mouse you do not need the **Force Trim** keybind. The trim follows on its own after you release the controls. See [Rate Command]({{ '/flying/flight-model/' | relative_url }}#rate-command).

HeliSim has four settings for the trim (see [Settings]({{ '/getting-started/settings/' | relative_url }})):

| Setting | What It Does |
| --- | --- |
| Cyclic Center Trim Mode | After you trim, the cyclic is locked out until you bring the stick back to center. |
| Pedal Center Trim Mode | The same, for the pedals. |
| Springless Cyclic | Turns cyclic force trim off. For force feedback sticks and sticks with no spring. |
| Springless Pedals | Turns pedal force trim off. For force feedback pedals and pedals with no spring. This also turns the heading hold off. |

## Attitude Hold {#attitude-hold}

The attitude hold is always on in flight. There is nothing to engage.

- With the stick near its trim position it holds the pitch and roll attitude you trimmed.
- Move the stick further and you fly through it. Back near the trim position, it holds again.
- It is a pure attitude hold at every speed. It does not hold airspeed and it does not hold a position over the ground. For those, use the flight director's [IAS](#ias) and [HVR](#hvr) modes.

> The **Attitude Hold** keybind does nothing in the H-60, because the attitude hold is always on.
{: .note}

## Heading Hold {#heading-hold}

The heading hold and the turn coordination work on the pedals.

- In the hover they hold the heading.
- As speed builds toward 50 kt they change over to keeping the trim ball centered.
- Releasing **Force Trim** sets the new heading.

They are off with the **Springless Pedals** setting, and off while auto pedal has the pedals. With keyboard, gamepad button or mouse pedals, [Auto Pedal]({{ '/flying/flight-model/' | relative_url }}#auto-pedal) does this work.

## Altitude Hold {#altitude-hold}

Bind **Altitude Hold** to use it. It works with every control scheme.

1. Fly level. The hold only engages within 200 ft/min of level flight.
2. Press **Altitude Hold**. The aircraft holds the altitude it has.
3. To leave it, press **Altitude Hold** again, press **Hold Modes Off**, or move the collective.
{: .steps}

| Conditions When You Engage | It Holds |
| --- | --- |
| Below 1,428 ft above the ground and under 40 kt ground speed | Radar altitude |
| Otherwise | Barometric altitude |

- It holds the altitude through a turn.
- It drops out when you move the collective a little (about 5% from where it was when you engaged), and when engine torque reaches 98%.
- There is no light or message for this hold in 0.8.0. If the aircraft starts to climb or sink, it has dropped out.

> The **Altitude Beep Up** and **Altitude Beep Down** keybinds do nothing in the H-60.
{: .note}

This hold is separate from the flight director. The flight director's RALT, ALT and ALTP modes are stronger: they move the collective lever for you.

## Flight Director Panel {#flight-director-panel}

<img src="{{ '/images/uh60m/guides-flight-director-panel-665984f3ea.png' | relative_url }}" alt="The flight director panel, with the RALT, ALTP, ALT, IAS and HDG readouts and knobs, and the FMS and HVR keys">

There is one panel for each pilot. Both show the same modes and targets, and either pilot can work them.

From 0.8.0 the panel looks the same as before, but the modes behave differently. Read this section before you use them.

### What Is Implemented

| On the Panel | Mode | What It Does |
| --- | --- | --- |
| `RALT`{: .vab} | Radar altitude | Holds a height above the ground, with the collective. |
| `ALT`{: .vab} | Barometric altitude | Holds a barometric altitude, with the collective. |
| `ALTP`{: .vab} | Altitude preselect | Climbs or descends to the altitude you set, then holds it. |
| `IAS`{: .vab} | Airspeed | Holds an airspeed, with pitch. |
| `HDG`{: .vab} | Heading | Turns to a heading and holds it. |
| `FMS`{: .vab} | Navigation | Flies toward the selected FMS waypoint. |
| `HVR`{: .vab} | Hover | Slows the aircraft to a stop and holds it over that spot. |

### What Is Not Implemented Yet

These keys and knobs are on the panel but are not simulated in 0.8.0.

| On the Panel | Purpose on the Real Aircraft |
| --- | --- |
| `GS`{: .vab} | Glideslope mode, for an instrument approach. |
| `VS`{: .vab} | Vertical speed mode. |
| `CPLD`{: .vab} | Couples the flight director to the flight controls, or uncouples it. In the mod, every mode is coupled as soon as you engage it. |
| `GO ARND`{: .vab} | Go-around mode. |
| `DECL`{: .vab} | Deceleration mode. |
| **NAV SRC / OBS** knob | Selects the navigation source and course. |
| **BRG 1 / BRG 2** knob | Selects what the bearing pointers show. |
| **REF SEL** and **REF ADJ** knobs | Select and set reference values. |

> The glideslope, vertical speed, go-around and deceleration modes, the couple key and the NAV SRC / OBS, BRG 1 / BRG 2, REF SEL and REF ADJ knobs are not implemented yet in 0.8.0.
{: .note}

### Before You Engage a Mode

- The flight director needs DC power and hydraulic pressure. If either is lost, every mode drops.
- **ALT, ALTP, IAS, HDG and FMS need at least 50 kt of airspeed.** They drop out when you slow below 48 kt.
- **RALT** works at any speed.
- **HVR** engages only in the air, at 40 kt ground speed or less.
- **IAS, HDG, FMS and HVR** cannot be engaged on the ground.
- Only one mode of each group can be on at a time. Engaging one turns the others in its group off.

| Group | Modes |
| --- | --- |
| Vertical (collective) | RALT, ALT, ALTP |
| Speed (pitch) | IAS, HVR |
| Turning (roll) | HDG, FMS |

You can combine one mode from each group, for example ALT, IAS and HDG together.

> Stay on the controls. The flight director will not avoid terrain, and it can drop a mode without a warning sound. Watch the mode lights and the instruments.
{: .warning}

### Engage and Disengage

1. Press the key under the mode's name. Its light comes on.
2. Press the same key again to turn the mode off.
{: .steps}

**RALT, ALT, IAS and HDG engage on what the aircraft is doing now.** The target jumps to your present height, altitude, airspeed or heading, and the mode holds it. Turn the knob afterwards to fly to a new value.

**ALTP is different.** It keeps the target you set and flies to it.

### The Knobs

Each of the five knobs sets the target shown above it. Scroll the mouse wheel on a knob, or drag it.

| Knob | Range | One Scroll Step |
| --- | --- | --- |
| RALT | 0 to 1,000 ft | 10 ft |
| ALTP | 0 to 20,000 ft | 100 ft |
| ALT | 0 to 20,000 ft | 100 ft |
| IAS | 0 to 200 kt | 10 kt |
| HDG | 0 to 359 degrees | 5 degrees |

- **Clicking a knob** sets its target to the aircraft's present value. It does not engage the mode.
- You can change a target while the mode is on. The aircraft follows smoothly.
- The targets also show as markers on the [Primary Flight Display]({{ '/displays/mfd/pfd/' | relative_url }}) and the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}).

> All values are in feet, knots and degrees.
{: .note}

### Keybinds

Every mode and target also has a keybind, in the game's controls menu under **HeliSim Flight Controls**. None are bound by default.

| Keybinds | What They Do |
| --- | --- |
| **FD Radar Altitude**, **FD Barometric Altitude**, **FD Altitude Preselect**, **FD Airspeed**, **FD Heading**, **FD Nav Coupled**, **FD Hover** | Turn a mode on or off. |
| **FD ... Up**, **FD ... Down** | Step a target up or down. |
| **FD ... Sync** | Set a target to the aircraft's present value. |
| **FD ... Target** | Set a target with an axis. |

## The Flight Director Modes

### RALT: Radar Altitude {#ralt}

Holds a height above the ground, from 0 to 1,000 ft.

> RALT does not look ahead. It only reacts to the ground under the aircraft, so it is dangerous at low level over rough terrain.
{: .warning}

> The RALT target cannot be more than 1,000 ft, so engage RALT at or below 1,000 ft above the ground.
{: .warning}

### ALT: Barometric Altitude {#alt}

Holds the barometric altitude, the one the altimeter shows. Engage it, then turn the ALT knob to climb or descend to another altitude.

### ALTP: Altitude Preselect {#altp}

1. Set the altitude you want with the ALTP knob.
2. Press `ALTP`{: .vab}. The aircraft climbs or descends to that altitude.
3. Within 50 ft of the target, ALTP hands over to ALT. The ALTP light goes out, the ALT light comes on, and ALT holds the altitude.
{: .steps}

### How the Vertical Modes Fly

- They move the collective lever for you.
- They climb or descend at up to 1,000 ft/min.
- They do not take the engines past the continuous torque limit. At that limit the climb slows down.
- **Moving the collective yourself turns the vertical mode off** and gives the lever back to you. With a collective axis, first bring your lever to where the collective is.

### IAS: Airspeed {#ias}

Holds airspeed by changing the pitch attitude. The speed changes at up to 2 kt per second and the pitch stays within 15 degrees.

IAS does not move the collective. Set the power yourself, or use a vertical mode together with it.

### HDG: Heading {#hdg}

Turns to the heading target and holds it. It turns at a standard rate of 3 degrees per second, with no more than 30 degrees of bank, and rolls out on the heading.

### FMS: Navigation {#fms}

Flies toward the waypoint selected in the [Flight Management System]({{ '/displays/fms/' | relative_url }}). It turns the same way HDG does.

- FMS cannot be engaged with no waypoint selected, and it drops out if the waypoint is removed.
- The waypoint used is the one selected by the pilot flying the aircraft.
- The HDG target does not change while FMS is on.

### HVR: Hover {#hvr}

1. Slow to 40 kt ground speed or less.
2. Press `HVR`{: .vab}.
3. The aircraft slows at about 4 kt per second, stops, and then holds its position over the ground.
{: .steps}

- HVR drops out if the ground speed goes above 40 kt.
- HVR does not hold height. Use RALT with it, or fly the collective yourself.
- If you fly the cyclic while HVR is on, it lets you. When you let go, it slows the aircraft again and holds the new spot.

## Flying While a Mode Is On

You can always fly through the flight director.

### Keyboard and Mouse

- Use the pitch or roll keys, or the mouse, as normal. The flight director stands aside on the cyclic while you do.
- When you let go and the aircraft has settled, IAS and HDG go back to their targets. HVR stops over the new spot.

### Stick

- Moving the stick more than a little from its trim position makes the flight director stand aside on that axis. Back near the trim position, it takes over again.
- Holding **Force Trim** makes it stand aside on the whole cyclic. When you release, IAS and HDG go back to their targets and HVR stops over the new spot.

### Beep Trim

With a mode on, the **Beep Trim** keybinds move the mode's target instead of the stick:

| Beep Trim | Mode On | Effect |
| --- | --- | --- |
| Forward / Backward | IAS | Airspeed target up or down, 2 kt per second. |
| Left / Right | HDG | Heading target left or right, 3 degrees per second. |
| Any direction | HVR | Moves the aircraft slowly in that direction, 1 kt more per second held. Beep back to a stop and it holds the new spot. |

## Stabilator

The stabilator moves on its own with airspeed and needs DC power. Its schedule, and what happens when it is damaged, are in [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}#stabilator).

> The manual stabilator slew and the stabilator test are not implemented yet in 0.8.0.
{: .note}

## Keyboard Assists

Keyboard and mouse cyclic input is a rate command, auto pedal works the pedals for keyboard, gamepad button and mouse users, and auto taxi makes the pitch keys hold a taxi speed on the wheels. All three are described in [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}#keyboard-and-mouse).
