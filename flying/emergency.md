---
title: Emergency Procedures
lead: "The failures the H-60 can have in 0.8.0, how each one shows in the cockpit, and what to do about it."
keywords: [emergency, engine failure, ENG OUT, single engine, dual engine failure, autorotation, low rotor, LOW ROTOR RPM, transmission, chip, tail rotor, T/R QUAD FAIL, hydraulics, HYD PUMP FAIL, generator, GEN FAIL, APU FAIL, fuel low, crossfeed, stabilator, master caution, fire, jettison, overspeed, overtorque]
seats: [PLT, CPLT]
---

## General

This page covers only failures the mod produces in 0.8.0. A real UH-60M failure that the mod does not model is listed as not implemented yet.

Failures come from battle damage, from flying past a limit, or from running out of something (fuel, rotor speed, electrical power). Most of them stay until the aircraft is repaired. What each hit does to the aircraft is in [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).

### How a Failure Shows

| Indication | Where | What It Means |
| --- | --- | --- |
| Caution | [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}), with the MASTER CAUTION capsules lit | Something has failed or needs action. Press a MASTER CAUTION capsule to acknowledge it. A caution can be acknowledged once it has been up for two seconds. |
| Advisory | EICAS | A system is on or in an unusual state. No acknowledgement. |
| ENG OUT lamps, one for each engine | Warning panel | That engine has failed, or its Ng is below 63% with its **ENG PCL** at **FLY**. |
| LOW ROTOR RPM lamp | Warning panel | Nr is below 95% with an engine running, or below 90% with both engines off. |
| Warning tones | Headset | The engine-out tone and the low-rotor tone sound only in the air, and only with battery power. |

Every caution and advisory is listed in [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}).

### Landing Terms

| Term | Meaning |
| --- | --- |
| Land immediately | Put the aircraft down now, wherever you are. Staying in the air is more dangerous than the landing. |
| Land as soon as possible | Land at the nearest place where a safe landing can be made. |
| Land as soon as practicable | Continue to a suitable landing site. Do not continue the mission. |

## Fire

> Fire detection and fire extinguishing are not implemented yet in 0.8.0. The FIRE warning lamp, the fire handles and the extinguisher switch are not simulated. See [Fire Protection]({{ '/aircraft/fire/' | relative_url }}).
{: .note}

## Engines {#engines}

| Indication | Cause | Action |
| --- | --- | --- |
| `CHIP ENG 1`{: .mpd}, `CHIP ENG 2`{: .mpd} | That engine is damaged to half or more. | See [Damaged Engine](#damaged-engine). |
| `ENG 1 OIL PRESS`{: .mpd}, `ENG 2 OIL PRESS`{: .mpd} | That engine's oil pressure is low. A badly damaged engine loses its oil. | See [Damaged Engine](#damaged-engine). |
| `ENG 1 STARTER ON`{: .mpd}, `ENG 2 STARTER ON`{: .mpd} | The starter is turning that engine. Normal during a start. | None. To stop the starter, set **AIR SCE** to **OFF**. |
| One ENG OUT lamp | That engine has stopped. | See [Single Engine Failure](#single-engine-failure). |
| Both ENG OUT lamps | Both engines have stopped. | See [Dual Engine Failure](#dual-engine-failure). |

### Why an Engine Stops

- **Damage.** An engine that is fully damaged fails. It cannot be restarted until it is repaired.
- **No fuel.** Its tank is empty, or its **FUEL SYS** lever is at **OFF**. This engine can be restarted once it has fuel.
- **Overspeed.** Above 110% Ng or about 120% Np the engine shuts itself down. It cannot be restarted until it is repaired. This happens when the transmission breaks apart and the engines lose their load.
- **ENG PCL** set to **OFF**.

### Damaged Engine {#damaged-engine}

A damaged engine gets worse by itself while it runs, and faster the worse it is. With `CHIP ENG 1`{: .mpd} or `CHIP ENG 2`{: .mpd} showing, expect that engine to fail within a few minutes. Once its oil is gone it fails sooner.

Running past a limit damages an engine too: Ng, Np and TGT above their limits for longer than allowed, and a TGT above 851 °C during a start. The limits are in [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}).

1. Establish single engine flight on the other engine: lower the collective and fly at about 70 kt if you can.
2. Set the damaged engine's **ENG PCL** to **OFF**. A stopped engine does not get worse.
3. Land as soon as possible.
{: .steps}

If you need the damaged engine to stay in the air, leave it running and land as soon as possible. Do not expect it to last.

### Single Engine Failure {#single-engine-failure}

One engine can keep the aircraft flying, but not at every weight and speed. The power needed is lowest at about 60 to 80 kt. A hover takes much more: a loaded aircraft cannot hover on one engine.

1. **Lower the collective** to keep Nr. If the LOW ROTOR RPM lamp is lit, lower it more.
2. Fly at about 70 kt. Turn toward a place where you can land.
3. Keep the torque of the running engine at or below **135%**. More than 10 seconds above it damages the drive train, and above 144% the damage starts at once.
4. Check why the engine stopped: fuel in its tank, **FUEL SYS** not at **OFF**, **ENG PCL** at **FLY**.
5. Land as soon as practicable. Fly the approach with as little hover as you can: keep some forward speed until you are close to the ground, or make a slow rolling landing on a flat surface.
{: .steps}

With one engine out, the running engine is allowed a higher TGT before its limiter holds it back.

> Close to the ground at low speed there may not be enough power on one engine to stop the descent. If the rotor droops and you cannot fly away, level the aircraft and cushion the landing with the collective that is left.
{: .warning}

### Engine Restart in Flight {#engine-restart}

Only an engine that stopped for lack of fuel, or was shut down with its lever, can be restarted. A failed or overspeed engine cannot.

1. Set the stopped engine's **ENG PCL** to **OFF**.
2. Give it fuel: set its **FUEL SYS** to **XFD** to feed it from the other tank, or to **DIR** if its own tank has fuel.
3. Set **AIR SCE** to **ENG**. The running engine, with its lever at **FLY**, supplies the bleed air.
4. Check **Engine Ignition** is **ON**.
5. Press the engine's starter.
6. Set its **ENG PCL** to **IDLE**. Wait for the starter caution to go out and Ng to settle at about 68%.
7. Set its **ENG PCL** to **FLY**.
{: .steps}

### Dual Engine Failure {#dual-engine-failure}

With both engines out the aircraft can only autorotate.

1. **Lower the collective at once**, fully. The rotor slows down quickly with the collective up.
2. Hold about 70 to 80 kt.
3. Control Nr with the collective. With the collective fully down at speed, Nr keeps rising past 100%: raise the collective a little to hold it near 100%.
4. Pick a landing area ahead. The descent is steep.
5. Near the ground, raise the nose to slow down.
6. Level the aircraft and raise the collective to cushion the touchdown.
7. Once on the ground, lower the collective and set the parking brake.
{: .steps}

What you lose on the way down:

- **Below 85% Nr** the main generators drop off line. Without AC power there is no DC power: the stability augmentation, the trim, the holds and the flight director stop, and the stabilator stays where it is. The batteries keep the battery bus alive.
- **Below 45% Nr** the hydraulic pumps stop. See [Hydraulics](#hydraulics).

Keep Nr up and you keep both.

If you have height and time, the APU gives AC power back whatever the rotor is doing: set **Fuel Pump** to **APU BOOST**, **APU CONT** to **ON** and **APU GEN** to **ON**. It needs battery power, fuel in the No.1 tank and a charged accumulator.

See also [Autorotation]({{ '/flying/flight-model/' | relative_url }}#autorotation).

## Rotor Speed {#rotor-speed}

| Indication | Cause | Action |
| --- | --- | --- |
| LOW ROTOR RPM lamp and tone | You are asking for more power than the engines can give, or an engine has stopped. | **Lower the collective** until Nr comes back. |

The rotor droops when the torque you ask for is more than the engines can produce. This happens sooner when the aircraft is heavy, high or hot, and on one engine. Nr can take several seconds to recover. Close to the ground there may not be enough height.

The lamp is also lit on the ground during every start, until Nr passes 95%.

## Drive Train {#drive-train}

| Indication | Cause | Action |
| --- | --- | --- |
| `MAIN XMSN PRESS`{: .mpd} | The main transmission is damaged to half or more. | Land as soon as possible. |
| `CHIP MAIN MDL SUMP`{: .mpd} | The main transmission is heavily damaged. | Land immediately. |
| `T/R QUAD FAIL`{: .mpd} | The intermediate gearbox, the tail rotor gearbox or the tail rotor is heavily damaged. | See [Tail Rotor](#tail-rotor). |

### Main Transmission {#main-transmission}

The transmission is damaged by hits and by torque above the limits for longer than allowed (see [Limits]({{ '/flying/flight-model/' | relative_url }}#limits)). Like an engine, a damaged transmission gets worse by itself while it turns, and faster the worse it is. Lower torque does not stop this, but high torque speeds it up. As it gets worse the torque readings start to jump.

What to expect, with the rotor turning:

1. `MAIN XMSN PRESS`{: .mpd} shows. You have a few minutes.
2. `CHIP MAIN MDL SUMP`{: .mpd} shows. You have less than a minute.
3. The transmission stops driving its accessories. Both main generators and both hydraulic pumps drop off line, the flight controls stop answering and the tail rotor is no longer driven.
4. The transmission breaks apart. Both rotors are lost and both engines overspeed and shut down.

So with `MAIN XMSN PRESS`{: .mpd} showing, reduce power, head for the nearest place to land, and be on the ground before the second caution. Do not try to reach base.

### Tail Rotor {#tail-rotor}

`T/R QUAD FAIL`{: .mpd} means the tail rotor or its drive is badly damaged. Two things can follow:

- **The pedals stop working.** With the intermediate or tail rotor gearbox failed, the tail rotor no longer answers the pedals. It stays at the setting it had.
- **The tail rotor stops giving thrust.** With the tail rotor itself destroyed, or the vertical fin or tail boom broken off, there is nothing to hold the nose against the main rotor. The nose swings right.

In both cases you steer the nose with power and speed:

- More collective swings the nose right. Less collective swings it left.
- Forward speed helps keep the aircraft straight.

1. Do not slow down. Keep the airspeed you have, or gain some.
2. Use small collective changes to find a power setting and speed where the aircraft flies nearly straight.
3. Fly to an area where you can make a rolling landing.
4. Make a shallow approach, keeping speed until just above the ground. Land rolling, with the nose as straight as you can get it.
5. If the aircraft spins and you cannot stop it, lower the collective and autorotate. With the collective down there is little torque to turn the nose.
{: .steps}

## Electrical {#electrical}

| Indication | Cause | Action |
| --- | --- | --- |
| `GEN 1 FAIL`{: .mpd} or `GEN 2 FAIL`{: .mpd} | That generator is not on line: its switch is **OFF**, or Nr is below 85%. | Check the **NO.1 GEN** and **NO.2 GEN** switches are **ON**. One generator powers the whole aircraft. |
| Both `GEN 1 FAIL`{: .mpd} and `GEN 2 FAIL`{: .mpd} | No AC power from the main generators. | See below. |
| `STBY INST NOT ARMD`{: .mpd} | **STBY INST** is not at **ARM**. | Set **STBY INST** to **ARM**. Armed, the standby instrument runs on battery power alone. |

With both main generators off line the aircraft has no AC power, and with no AC power it has no DC power. Only the battery bus is left.

- The stability augmentation, the trim, the holds and the flight director stop. The stabilator stays where it is.
- The backup hydraulic pump cannot run.
- The batteries drain. Two full batteries last about 11 minutes.

1. Check Nr. If it is below 85%, lower the collective to get it back: the generators come on line again by themselves.
2. Check the **NO.1 GEN** and **NO.2 GEN** switches are **ON**.
3. If the generators stay off line, start the APU and set **APU GEN** to **ON** (**Fuel Pump** to **APU BOOST**, **APU CONT** to **ON**, **APU GEN** to **ON**). `APU GEN ON`{: .mpd} shows and the aircraft has AC and DC power again.
4. Land as soon as practicable.
{: .steps}

> A failure of a single generator from damage is not implemented yet in 0.8.0. The generators only drop off line with their switch or with low rotor speed.
{: .note}

## Hydraulics {#hydraulics}

| Indication | Cause | Action |
| --- | --- | --- |
| `HYD PUMP 1 FAIL`{: .mpd}, `HYD PUMP 2 FAIL`{: .mpd} | That main pump is below 2000 psi. | See below. |
| `PRI SERVO 1 FAIL`{: .mpd}, `PRI SERVO 2 FAIL`{: .mpd}, `T/R SERVO 1 FAIL`{: .mpd} | That pump is below 2000 psi and the backup pump is not running. | See below. |
| `T/R SERVO 2 ON`{: .mpd} (advisory) | The No.1 system has lost pressure in flight or with the rotor turning. The second tail rotor servo has taken over. | None. |
| `BACK UP PUMP ON`{: .mpd} (advisory) | The backup pump is running. It runs to refill the APU accumulator. | None. |

Both main pumps are driven by the transmission. They work as long as the rotor turns above 45% Nr. In 0.8.0 they are lost together, in two cases:

- **Nr falls below 45%**, for example with both engines out and the collective held up.
- **The main transmission stops driving its accessories** (see [Main Transmission](#main-transmission)).

With both main pumps down, **the flight controls stop answering**. The cyclic, the collective and the pedals stay where they were. The backup pump does not power the flight controls in 0.8.0, even though the servo cautions go out while it runs.

The controls answer again as soon as a main pump has pressure, which means Nr back above 45%. With the engines running they bring the rotor back up by themselves. In an autorotation the only way is never to let Nr fall that far.

> There is no way to fly the aircraft with both hydraulic systems lost. Do not let Nr decay in an autorotation.
{: .warning}

> A failure of one hydraulic pump on its own, and hydraulic leaks, are not implemented yet in 0.8.0. The **BACKUP HYD PUMP** switch is not simulated: the backup pump is automatic.
{: .note}

All of these cautions are normal on the ground with the rotor stopped. See [Start-Up]({{ '/flying/startup/' | relative_url }}).

## APU {#apu}

| Indication | Cause | Action |
| --- | --- | --- |
| `APU FAIL`{: .mpd} and the APU FAIL lamp | The APU is damaged, or **APU CONT** is **ON** and the start could not happen: no fuel in the No.1 tank, or less than 2400 psi in the accumulator. | Set **APU CONT** to **OFF**. See [Failed APU Start]({{ '/flying/startup/' | relative_url }}#failed-apu-start). |
| `APU ACCUM LOW`{: .mpd} and the ACC LOW lamp | The APU accumulator is below 2600 psi, or not yet full again. Normal after every APU start. | Keep AC power on until it goes out. Do not shut down with it showing. |

A damaged APU cannot be started until it is repaired.

## Fuel {#fuel}

| Indication | Cause | Action |
| --- | --- | --- |
| `FUEL 1 LOW`{: .mpd} | Less than 172 lb in the No.1 tank. | Land as soon as practicable. |
| `FUEL 2 LOW`{: .mpd} | Less than 172 lb in the No.2 tank. | Land as soon as practicable. |
| Both | Less than 172 lb in each tank. | Land as soon as possible. |

Each engine feeds from its own tank with its **FUEL SYS** lever at **DIR**. When a tank runs dry, its engine stops.

If one tank is much lower than the other, for example after one engine has failed, set the **FUEL SYS** lever of the engine on the low tank to **XFD**. That engine then feeds from the other tank. With both engines on one tank, that tank empties twice as fast.

The APU burns fuel from the No.1 tank while it runs.

## Flight Controls {#flight-controls}

| Indication | Cause | Action |
| --- | --- | --- |
| `STAB DEGRADED`{: .mpd} (advisory) | The stabilator is damaged. It still works. | Land as soon as practicable. |
| `STAB MANUAL MODE`{: .mpd} | The stabilator is heavily damaged. It has stopped moving and stays where it was. | See below. |

With the stabilator stuck, it no longer follows airspeed, so the cyclic position the aircraft needs changes more than usual as the speed changes. Avoid large speed changes, slow down gently for the approach, and land as soon as practicable.

> The manual stabilator slew is not implemented yet in 0.8.0, so a stuck stabilator cannot be moved.
{: .note}

The stability augmentation, the trim, the holds and the flight director stop without DC power or without No.2 hydraulic pressure. There is no caution for this in 0.8.0. The aircraft can be flown without them, but it is less steady and the flight director modes drop. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

## Structural Damage {#structural-damage}

Pulling too much g wears the aircraft out. Above about 3.5 g the airframe builds up fatigue, faster the harder you pull, and the fatigue stays until the aircraft is repaired.

- A main rotor blade can go out of track, lose its tip cap or separate. You feel this as a shake in the cockpit, once per rotor turn.
- With high fatigue the stabilator, the vertical fin and finally the tail boom can break off.
- An unbalanced rotor damages the transmission.

If the cockpit starts to shake after a hard manoeuvre, fly gently, keep the g low and land as soon as possible. A lost vertical fin or tail boom also takes the tail rotor with it: see [Tail Rotor](#tail-rotor).

## Vortex Ring State

A fast descent at low airspeed puts the aircraft into vortex ring state. The camera shakes and the descent gets worse. Lower the nose and gain airspeed. See [Vortex Ring State]({{ '/flying/flight-model/' | relative_url }}#vortex-ring-state).

## Survivability Equipment

| Indication | Cause | Action |
| --- | --- | --- |
| `CMWS FAIL`{: .mpd} | The missile warning system is damaged. | Expect no missile warnings. See [Survivability]({{ '/weapons/ase/' | relative_url }}). |

## Stores Jettison {#stores-jettison}

The **Jettison All Stores** button in the cockpit drops every store on the pylons: rocket pods and missile launchers with what is left in them. The M230 chain guns are not dropped. Use it to lose weight when you are short of power, for example on one engine. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).

## Not Implemented Yet

These real UH-60M emergencies have no counterpart in 0.8.0:

- Engine, APU and cabin fire.
- Engine and transmission oil temperature.
- Failure of a single generator, a single hydraulic pump, or a hydraulic leak.
- Failure of a single SAS channel, the trim or the flight path stabilization, and their cautions.
- Manual stabilator control.
- Wheel brake failure. There are no toe brakes.
