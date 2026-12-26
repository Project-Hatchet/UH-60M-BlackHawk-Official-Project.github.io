---
title: Your First Flight
lead: "A short guided flight in single player: start-up, hover, a circuit and a landing, with links to the detailed pages."
keywords: [first flight, tutorial, hover, takeoff, landing, taxi, beginner, quick start, circuit, traffic pattern]
---

This walk-through uses the default keyboard controls with auto pedal on. With a stick and pedals the steps are the same, and you work the pedals and the trim yourself.

## Setup

1. Check your binds. You need the cockpit cursor, the flight controls, **Parking Brake - Release/Set** and **Tail Wheel - Unlock/Lock**. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).
2. Check the HeliSim settings under **Options > Addon Options > BradMick's HeliSim**. On a keyboard, leave **Keyboard/Gamepad & Mouse Auto Pedal** and **Keyboard & Mouse Auto Taxi** on. See [Addon Settings]({{ '/getting-started/settings/' | relative_url }}#helisim).
3. In the Eden editor, place a **UH-60M Blackhawk** from **BLUFOR > NATO > Hatchet H-60** on an airfield or an open, level area, in daylight.
4. Make yourself the pilot and press **Play Scenario**.
{: .steps}

The aircraft is cold: everything off, the rotor stopped, the parking brake set and the tail wheel locked.

> Press **Help Mode** (<kbd>Left Ctrl</kbd>+<kbd>H</kbd> by default) to see your interaction keys and labels on the battery switches and the FMS units.
{: .tip}

## Start-Up

Follow the [Start-Up]({{ '/flying/startup/' | relative_url }}) procedure from the batteries to both power control levers at FLY. Keep the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page up while you work.

The aircraft is ready when:

- Np and Nr are at 100%.
- The `GEN 1 FAIL`{: .mpd} and `GEN 2 FAIL`{: .mpd} cautions are out.
- The **Rotor Brake** is **OFF**.

Leave the parking brake set for now. The `PARKING BRAKE ON`{: .mpd} advisory shows while it is set.

## Hover

1. Leave the cyclic alone and raise the collective slowly (<kbd>Left Shift</kbd>). The lever stays where you leave it.
2. As the aircraft leaves the ground, stop raising the collective. Auto pedal holds the heading for you.
3. Hold the aircraft still with short taps on <kbd>W</kbd> <kbd>S</kbd> <kbd>A</kbd> <kbd>D</kbd>. A tap asks for a slow rate. When you release the key, the aircraft holds the attitude it has.
4. Settle at about 10 ft and practise holding one spot.
{: .steps}

A steady hover sits left side low, about 2.4 degrees. This is normal. If you hold the aircraft level instead, it drifts sideways.

If you fly the pedals yourself: raising the collective needs left pedal, and the hover takes about a third left pedal.

## Circuit

### Takeoff and Climb

1. From the hover, hold <kbd>W</kbd> until the nose is a little below the horizon, then release. The aircraft keeps that attitude and accelerates.
2. Add collective to climb as the speed builds.
3. Climb to about 500 ft above the ground and turn back parallel to your landing area.
{: .steps}

Use the pedals to centre the trim ball, not to line the nose up. With auto pedal on, HeliSim does this for you above 50 ft and 50 kt ground speed.

### Level Flight

1. Raise the nose a little with <kbd>S</kbd> and lower the collective until the climb stops.
2. Watch airspeed, altitude and vertical speed on the [PFD]({{ '/displays/mfd/pfd/' | relative_url }}).
3. If you bound **Altitude Hold**, press it once you are level. It engages only within 200 ft/min of level flight, and drops out when you move the collective.
{: .steps}

### Approach

1. Slow down early. Raise the nose a little and lower the collective.
2. Turn toward your landing area and keep a shallow, steady descent.
3. Keep slowing as you get closer, and let the aircraft settle into a hover over the spot.
{: .steps}

> Do not descend fast at low airspeed. A descent of more than about 2,000 ft/min below about 24 kt puts the aircraft into vortex ring state: the camera starts to shake, and it gets worse as the descent gets faster. Lower the nose to gain airspeed. See [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}).
{: .warning}

### Landing

1. Add collective to stop the descent in a low hover.
2. Lower the collective slowly until the wheels take the weight.
3. Lower the collective fully.
{: .steps}

## Taxi

With **Keyboard & Mouse Auto Taxi** on, the pitch keys ask for a taxi speed while you are on the wheels.

1. Release the parking brake. `PARKING BRAKE ON`{: .mpd} goes out.
2. Unlock the tail wheel so that you can turn.
3. Keep the collective low.
4. Hold <kbd>W</kbd>: the aircraft rolls forward and holds 6 kt. Release the key and it stops.
5. Hold <kbd>Q</kbd> or <kbd>E</kbd> to turn.
6. When you are parked, set the parking brake and lock the tail wheel.
{: .steps}

There is no indication for the tail wheel lock in 0.8.0.

## Shutdown

Follow the [Shutdown]({{ '/flying/shutdown/' | relative_url }}) procedure.

## Further Reading

- [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}): how the aircraft flies, ground handling, and flying with a stick and pedals.
- [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}): trim, the holds and the flight director.
- [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}) and [Using the MFDs]({{ '/displays/mfd/' | relative_url }}).
- [Helmet Display]({{ '/displays/hmd/' | relative_url }}): flight data in front of your eye.
- [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}).
- With a crew: [Crew Stations]({{ '/aircraft/crew/' | relative_url }}) and [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).
