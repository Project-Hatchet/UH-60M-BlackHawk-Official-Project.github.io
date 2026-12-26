---
title: Start-Up
lead: "The cold start from a dark cockpit to both engines at FLY: start the APU, start both engines on APU bleed air and bring the rotor up to speed."
keywords: [startup, start-up, cold start, APU, engine start, starter, power control lever, PCL, EICAS, accumulator, hand pump, backup pump, automatic engine startup, quick start, developer mode, APU panel, ACC LOW, APU FAIL, troubleshooting]
seats: [PLT, CPLT]
---

From 0.8.0 the H-60 runs on BradMick's HeliSim. The APU, the engines, the generators, the hydraulics and the fuel system are simulated, and the cockpit switches drive them. There is no supported shortcut: you start the aircraft with the switches, in order.

Either pilot can work every switch on this page. Click a switch in the cockpit, or bind its positions in the game's controls menu under **UH-60 HeliSim Cockpit Controls**. Every switch position used in the start has its own keybind, such as **APU CONT - On** or **Engine 1 PCL - Idle**. A keybind moves the switch the same way a click does, and the same limits apply.

In the procedures, **bold** text is a switch, lever or switch position. Text like `APU ON`{: .mpd} is a caution or advisory on the EICAS.

The systems behind the switches are described in [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}), [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}) and [Fuel System]({{ '/aircraft/fuel/' | relative_url }}).

## Changed in 0.8.0

> If you flew earlier versions, these will catch you out.
{: .note}

- The **Simple Startup** setting is gone, and there is no automatic start in the action menu. See [Auto Start](#auto-start).
- The APU needs pressure in its accumulator to start. One start uses the charge. The backup hydraulic pump refills it, and that pump needs AC power.
- A starter needs bleed air and **Engine Ignition** at **ON**. Without both, it does not turn the engine.
- The parking brake and the tail wheel lock are HeliSim controls with HeliSim keybinds. Bind them again. See [Wheels and Ground Handling]({{ '/flying/flight-model/' | relative_url }}#wheels).
- With the rotor stopped, the EICAS shows generator, hydraulic pump and servo cautions. They are normal until the rotor is up to speed.

## Before You Start

This is the start for a cold aircraft: everything off, rotor stopped. Keep the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page up while you work. It shows the engine gauges (Ng, TGT, Np, Nr, torque) and the cautions and advisories named below.

- The parking brake is set when the aircraft spawns. Leave it set.
- The tail wheel is locked when the aircraft spawns.
- The **Rotor Brake** must be **OFF** before the engines can go to FLY.
- The No.1 fuel tank must hold fuel. The APU draws from it.

### Cautions That Are Normal with the Rotor Stopped

These show on the EICAS until the rotor turns the pumps and generators.

| Caution | Why It Shows |
| --- | --- |
| `GEN 1 FAIL`{: .mpd}, `GEN 2 FAIL`{: .mpd} | The main generators are not on line. |
| `HYD PUMP 1 FAIL`{: .mpd}, `HYD PUMP 2 FAIL`{: .mpd} | The main hydraulic pumps are below 2000 psi. |
| `PRI SERVO 1 FAIL`{: .mpd}, `PRI SERVO 2 FAIL`{: .mpd}, `T/R SERVO 1 FAIL`{: .mpd} | No hydraulic pressure, and the backup pump is not running. |
| `STBY INST NOT ARMD`{: .mpd} | **STBY INST** is not at **ARM**. |

On APU power you will see the servo cautions go out while `BACK UP PUMP ON`{: .mpd} shows, and come back when the accumulator is full and the pump stops. They go out for good when the rotor is turning the main pumps.

## Before Starting the APU

1. Set **NO.1 BATT** and **NO.2 BATT** to **ON**.

   The battery bus comes up. The batteries now drain until a generator is on line, so do not wait long before the APU start. Two full batteries hold the aircraft for about 11 minutes.

2. Set **NO.1 GEN** and **NO.2 GEN** to **ON**.

   Nothing changes yet. The generators come on line by themselves once the rotor is up to speed.

3. Set **STBY INST** to **ARM**.

   `STBY INST NOT ARMD`{: .mpd} goes out. The standby instrument (ESIS) starts its boot countdown of 70 seconds. It boots again each time it gets power.

4. Set **Fuel Pump** to **APU BOOST**.

   The `PRIME BST PUMP ON`{: .mpd} advisory shows.
{: .steps}

## Starting the APU

1. Set **APU CONT** to **ON**.

   The APU takes about 5 seconds to come up to speed. Then the `APU ON`{: .mpd} advisory shows and the APU ON lamp lights. The start uses the accumulator's charge, so the `APU ACCUM LOW`{: .mpd} advisory shows and the ACC LOW lamp lights. This is normal.

   If `APU FAIL`{: .mpd} shows instead, see [Failed APU Start](#failed-apu-start).

2. Set **APU GEN** to **ON**.

   The `APU GEN ON`{: .mpd} advisory shows. The aircraft has AC power, and the batteries recharge in about a minute. The backup hydraulic pump starts by itself to refill the accumulator. After a few seconds `BACK UP PUMP ON`{: .mpd} shows, and the three servo cautions go out.
{: .steps}

## Before Starting the Engines

1. Set **AIR SCE** to **APU**.

   The APU now supplies bleed air to the starters.

2. Set **Engine Ignition** to **ON**.

3. Set **NO.1 FUEL SYS** and **NO.2 FUEL SYS** to **DIR**.

   Each engine now feeds from its own tank.

4. Check that the **Rotor Brake** is **OFF**.
{: .steps}

## Starting the Engines

1. Press **NO.1 Engine Starter**. One press is enough; you do not hold it.

   The `ENG 1 STARTER ON`{: .mpd} caution shows and Ng rises. The starter alone takes Ng to about 25%.

2. Set **NO.1 ENG PCL** to **IDLE**.

   Fuel comes in once Ng is above 23%. TGT rises, then falls back as the engine speeds up. At 52% Ng the starter cuts out and `ENG 1 STARTER ON`{: .mpd} goes out. The engine settles at idle, about 68% Ng. From starter to self-sustaining takes roughly half a minute.

3. Start the No.2 engine the same way: press **NO.2 Engine Starter**, then set **NO.2 ENG PCL** to **IDLE**. Wait for `ENG 2 STARTER ON`{: .mpd} to go out and Ng to settle at about 68%.

4. Set either **ENG PCL** to **FLY**. The other lever follows it, as long as its engine is running at idle.

   The lever takes 8 seconds to travel from IDLE to FLY, and the engines speed up with it.

5. Wait for Np and Nr to reach 100%.

   As the rotor speeds up, the main hydraulic pumps come up: `HYD PUMP 1 FAIL`{: .mpd}, `HYD PUMP 2 FAIL`{: .mpd} and the servo cautions go out. Above 85% Nr the main generators come on line: `GEN 1 FAIL`{: .mpd} and `GEN 2 FAIL`{: .mpd} go out. The LOW ROTOR RPM lamp stays lit until Nr passes 95%.
{: .steps}

> Watch TGT during each start. A TGT above 851 °C while the engine is starting damages it. An engine that was running a moment ago is still hot, and starts hotter than a cold one.
{: .warning}

### Abort Start {#abort-start}

To stop a start, set the engine's **ENG PCL** to **OFF**. To stop a starter that is turning an engine, set **AIR SCE** to **OFF**: without bleed air the start ends.

## After Starting the Engines

1. When `GEN 1 FAIL`{: .mpd} and `GEN 2 FAIL`{: .mpd} are out, set **APU GEN** to **OFF** and **APU CONT** to **OFF**.

   `APU GEN ON`{: .mpd} and `APU ON`{: .mpd} go out. If `APU ACCUM LOW`{: .mpd} is still showing, the main generators keep the backup pump running until the accumulator is full.

2. Set **Fuel Pump** to **OFF**, and set **AIR SCE** to **OFF** or **ENG**.

   `PRIME BST PUMP ON`{: .mpd} goes out.

3. Release the parking brake when you are ready to move. `PARKING BRAKE ON`{: .mpd} goes out.

4. Unlock the tail wheel if you are going to taxi.
{: .steps}

The takeoff is described in [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}). The shutdown is in [Shutdown]({{ '/flying/shutdown/' | relative_url }}).

## What the Aircraft Enforces

- **The APU** runs only with **APU CONT** at **ON**, a live battery bus, fuel in the No.1 tank, **Fuel Pump** at **APU BOOST**, and at least 2400 psi in the accumulator at the moment you switch it on. Take one away while it runs and the APU stops.
- **A starter** turns only with bleed air and with **Engine Ignition** at **ON**. Bleed air comes from the APU (**AIR SCE** at **APU**, APU up to speed) or from an engine (**AIR SCE** at **ENG**, an engine power lever at **FLY**). If the bleed air is lost, the start stops.
- **An engine** needs fuel. With its **FUEL SYS** lever at **OFF**, or its tank empty, it does not start and does not keep running. **DIR** feeds an engine from its own tank and **XFD** feeds it from the other tank.
- **An ENG PCL** does not go to **FLY** while the **Rotor Brake** is **ON**, or while the other engine is still starting.
- **The main generators** need their switches **ON** and the rotor above 85% Nr.

The **NO.1 FUEL BOOST PUMP** and **NO.2 FUEL BOOST PUMP** switches show the `BOOST PUMP 1 ON`{: .mpd} and `BOOST PUMP 2 ON`{: .mpd} advisories. An engine start does not need them. `PRIME BST PUMP ON`{: .mpd} shows while **Fuel Pump** is at **APU BOOST**, or while a starter is engaged.

> Starting the second engine from the first: with one engine's power lever at FLY and **AIR SCE** at **ENG**, that engine supplies the bleed air, and the APU is not needed for the second start.
{: .tip}

## APU Panel {#apu-panel}

The small lamp panel on the upper console is the APU panel. Three of its lamps work in 0.8.0:

| Lamp | Lit When |
| --- | --- |
| APU ON | The APU is up to speed. |
| APU FAIL | The APU is damaged, or **APU CONT** is **ON** and the start could not happen: no fuel for the APU, or too little accumulator pressure. |
| ACC LOW | The APU accumulator is below 2600 psi, and until it is full again. |

The lamps match the EICAS: `APU ON`{: .mpd} and `APU ACCUM LOW`{: .mpd} are advisories, and `APU FAIL`{: .mpd} is a caution.

> ACC LOW after every APU start is normal. One start uses the accumulator's charge, and the backup pump refills it in about 90 seconds once the aircraft has AC power.
{: .note}

## APU Accumulator {#apu-accumulator}

The APU is started by hydraulic pressure stored in an accumulator. It is the part of the start that most often catches crews out.

- A full accumulator holds 3000 psi. An APU start needs at least 2400 psi.
- One start uses the charge. Afterwards `APU ACCUM LOW`{: .mpd} shows and the ACC LOW lamp is lit.
- The backup hydraulic pump refills it. The pump needs AC power: the APU generator, or the main generators with the rotor above 85% Nr. A refill from empty takes about 90 seconds.
- The pump starts by itself when the accumulator falls below 2600 psi, and stops when it is full. `BACK UP PUMP ON`{: .mpd} shows while it runs. `APU ACCUM LOW`{: .mpd} goes out when the pump stops.
- A start with less than 2400 psi fails. It uses up the pressure that was left, and `APU FAIL`{: .mpd} shows until you set **APU CONT** to **OFF**.

So a second APU start needs AC power first. If the aircraft was shut down with `APU ACCUM LOW`{: .mpd} showing, the APU cannot be started again from the cockpit. Use the hand pump.

### Check Accumulator Pressure

This ACE interaction shows the accumulator pressure in psi. It is available:

- from outside, as an interaction on the aircraft;
- from any cabin seat, as a self interaction. It is not offered in the two pilot seats.

### Hand Pump APU Accumulator

This ACE self interaction refills the accumulator by hand. It is offered when all of these are true:

- you are in a cabin seat, not a pilot seat;
- the accumulator is low (below 2600 psi, or not yet full again);
- the aircraft has no electrical power at all, so both batteries must be **OFF**;
- nobody else is pumping.

It needs no tools. A progress bar runs while you pump. From empty, about 50 seconds gives enough for a start and 90 seconds fills it. If you stop early, you keep what you pumped. Pumping stops if you leave the aircraft or if someone switches the power on.

### Failed APU Start {#failed-apu-start}

1. Set **APU CONT** to **OFF**. `APU FAIL`{: .mpd} goes out.
2. Set **NO.1 BATT** and **NO.2 BATT** to **OFF**.
3. Have a crew member in the cabin use **Hand Pump APU Accumulator**.
4. Use **Check Accumulator Pressure** to confirm at least 2400 psi.
5. Start again from [Before Starting the APU](#before-starting-the-apu).
{: .steps}

## When a Start Fails {#when-a-start-fails}

| What You See | Check |
| --- | --- |
| APU does not start, no `APU FAIL`{: .mpd} | Batteries **ON**. **Fuel Pump** at **APU BOOST**. |
| `APU FAIL`{: .mpd} after **APU CONT** to **ON** | Accumulator below 2400 psi, or no fuel in the No.1 tank. Set **APU CONT** to **OFF**, then see [Failed APU Start](#failed-apu-start). |
| APU stops by itself | It lost one of the things it needs: battery power, **Fuel Pump** at **APU BOOST**, or fuel in the No.1 tank. |
| Starter pressed, Ng stays at zero | **AIR SCE** at **APU** with `APU ON`{: .mpd} showing. **Engine Ignition** at **ON**. **FUEL SYS** not at **OFF**. |
| Ng holds near 25%, no TGT rise | The **ENG PCL** is still at **OFF**. Set it to **IDLE**. |
| **ENG PCL** does not go to **FLY** | **Rotor Brake** is **ON**, or the other engine is still starting. |
| `GEN 1 FAIL`{: .mpd} or `GEN 2 FAIL`{: .mpd} stays on at 100% Nr | That generator's switch is **OFF**. |

## Auto Start {#auto-start}

There is no supported automatic start or quick start in 0.8.0. Start the aircraft with the cockpit switches.

> Changed in 0.8.0: the **Simple Startup** setting is removed, and the automatic start is no longer in the action menu by default.
{: .note}

What remains is a developer tool. With the **Developer Mode** setting on (Addon Options, **Hatchet H-60**, **Developer**), the pilot gets the action **Automatic Engine Startup (DEV)**. It works the same switches as a manual start and waits for the APU, the bleed air, each engine and the generators in turn.

It is not a supported way to start the aircraft:

- It is for developers and testers. Do not plan missions around it.
- Only the pilot can use it.
- It stops where it stands if a step fails, if the pilot leaves the seat, or if Developer Mode is switched off. The cockpit is left as it was at that moment.
- An aircraft started this way gets a "student driver" marking.

Developer Mode also shows a panel with live HeliSim values whenever you are in an H-60, and writes debug messages to chat and to the game log.
