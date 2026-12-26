---
title: Electrical, APU and Hydraulics
lead: "How the batteries, generators, APU, bleed air and hydraulic systems work in the mod, what you lose when one fails, and the cautions and advisories for each."
keywords: [electrical, battery, battery bus, generator, AC, DC, APU, APU CONT, APU GEN, accumulator, hand pump, backup pump, hydraulics, hydraulic pump, servo, bleed air, air source, standby instrument, external power, cautions]
seats: [PLT, CPLT]
---

These systems are simulated by BradMick's HeliSim, and the cockpit switches drive them. Either pilot can work every switch. The switches are shown on the [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}#upper-console). The order to use them in is on the [Startup]({{ '/flying/startup/' | relative_url }}) and [Shutdown]({{ '/flying/shutdown/' | relative_url }}) pages.

## Accessory Drive

The main generators and the two main hydraulic pumps are driven by the main transmission, so they turn with the rotor.

| Rotor Speed | Effect |
|---|---|
| Below 45% Nr | The No. 1 and No. 2 hydraulic pumps give no pressure. |
| Below 85% Nr | The main generators are off line. |
| 85% Nr and above | The main generators give power, if their switches are **ON**. |

The APU does not turn the accessory drive in the mod. With the rotor stopped, the APU generator is the only source of AC power, and the backup pump is the only hydraulic pump that can run.

A failed main transmission no longer drives the generators and the pumps. See [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).

## Electrical System

### Batteries

**NO.1 BATT** and **NO.2 BATT** connect the two batteries to the battery bus. The battery bus is live while at least one battery is switched on and holds enough charge.

- With no generator on line, the batteries drain. Two full batteries hold the aircraft for about 11 minutes.
- A battery that has drained too far no longer holds the bus up. With both batteries flat, the battery bus is dead and the APU cannot be started.
- The batteries recharge in about a minute once the aircraft has AC power.
- A heavily damaged battery (85% or more) gives no power.

The battery bus powers the cockpit displays, the APU start, the standby instrument and the warning tones.

### AC Power

| Source | Gives AC Power When |
|---|---|
| No. 1 and No. 2 generators | **NO.1 GEN** or **NO.2 GEN** is **ON** and the rotor is above 85% Nr. |
| APU generator | **APU GEN** is **ON** and the APU is up to speed. `APU GEN ON`{: .mpd} shows. |

Any one source is enough. AC power runs the backup hydraulic pump and recharges the batteries.

### DC Power

The DC bus is live whenever the aircraft has AC power. Batteries alone do not power it.

Without the DC bus you lose the stability augmentation, the trim, the hold modes and the flight director. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

### Standby Instrument

The standby instrument (ESIS) needs a live battery bus, and either AC power or **STBY INST** at **ARM**. With the switch at **ARM** it runs on battery power alone. It takes 70 seconds to boot each time it gets power.

### Not Implemented

> External power, the circuit breakers and the separate AC and DC buses of the real aircraft are not implemented in 0.8.0. The mod has one battery bus, one AC bus and one DC bus.
{: .note}

### Cautions and Advisories

| Message | Type | Shown When | What to Do |
|---|---|---|---|
| `GEN 1 FAIL`{: .mpd}, `GEN 2 FAIL`{: .mpd} | Caution | That generator gives no power. Its switch is off, or the rotor is below 85% Nr. | Normal with the rotor stopped. At 100% Nr, check that the generator's switch is **ON**. |
| `APU GEN ON`{: .mpd} | Advisory | The APU generator gives power. | None. |
| `STBY INST NOT ARMD`{: .mpd} | Caution | **STBY INST** is not at **ARM**. | Set **STBY INST** to **ARM**. |

There is no battery caution in 0.8.0. Watch the time when you are on battery power alone.

## Auxiliary Power Unit (APU)

The APU gives the aircraft AC power and bleed air on the ground, before the engines run.

### Starting and Running

The APU runs only while all of these are true:

- **APU CONT** is **ON**,
- the battery bus is live,
- **Fuel Pump** is at **APU BOOST**,
- the No. 1 fuel tank holds fuel,
- the accumulator held at least 2,400 psi at the moment you switched **APU CONT** on.

Take one away while it runs and the APU stops.

The APU takes about 5 seconds to come up to speed. Then `APU ON`{: .mpd} shows and the APU ON lamp lights. While it runs, it burns about 175 lb of fuel per hour from the No. 1 tank.

### What the APU Supplies

| Output | Needs |
|---|---|
| AC power | **APU GEN** at **ON**. |
| Bleed air for the engine starters | **AIR SCE** at **APU**. |

### Bleed Air {#bleed-air}

An engine starter needs bleed air. **AIR SCE** selects where it comes from.

| AIR SCE | Bleed Air Comes From |
|---|---|
| APU | The APU, once it is up to speed. |
| ENG | An engine whose power control lever is at **FLY**. |
| OFF | Nowhere. A starter that is turning an engine stops. |

### APU Accumulator {#apu-accumulator}

The APU is started by hydraulic pressure stored in an accumulator. It is the part of the start that most often catches crews out.

- A full accumulator holds 3,000 psi. An APU start needs at least 2,400 psi.
- One start uses the charge. Afterwards `APU ACCUM LOW`{: .mpd} shows and the ACC LOW lamp is lit. This is normal.
- The backup hydraulic pump refills it. The pump needs AC power: the APU generator, or the main generators with the rotor above 85% Nr. A refill from empty takes about 90 seconds.
- A start with less than 2,400 psi fails. It uses up the pressure that was left, and `APU FAIL`{: .mpd} shows until you set **APU CONT** to **OFF**.

So a second APU start needs AC power first. If the aircraft was shut down with `APU ACCUM LOW`{: .mpd} showing, the APU cannot be started again from the cockpit. Use the hand pump.

> Do not switch the APU off while `APU ACCUM LOW`{: .mpd} shows and the rotor is stopped. The APU generator is then the only source of AC power for the backup pump.
{: .warning}

#### Check Accumulator Pressure

This ACE interaction shows the accumulator pressure in psi. It is available:

- from outside, as an interaction on the aircraft;
- from any cabin seat, as a self-interaction. It is not offered in the two pilot seats.

#### Hand Pump APU Accumulator

This ACE self-interaction refills the accumulator by hand. It is offered when all of these are true:

- you are in a cabin seat, not a pilot seat;
- the accumulator is low (below 2,600 psi, or not yet full again);
- the aircraft has no electrical power at all, so both batteries must be **OFF**;
- nobody else is pumping.

It needs no tools. A progress bar runs while you pump. From empty, about 50 seconds gives enough for a start and 90 seconds fills it. If you stop early, you keep what you pumped. Pumping stops if you leave the aircraft or if someone switches the power on.

To recover from a failed APU start:

1. Set **APU CONT** to **OFF**. `APU FAIL`{: .mpd} goes out.
2. Set **NO.1 BATT** and **NO.2 BATT** to **OFF**.
3. Have a crew member in the cabin use **Hand Pump APU Accumulator**.
4. Use **Check Accumulator Pressure** to confirm at least 2,400 psi.
5. Start again from the first step of [Startup]({{ '/flying/startup/' | relative_url }}).
{: .steps}

### Cautions and Advisories

| Message | Type | Shown When | What to Do |
|---|---|---|---|
| `APU ON`{: .mpd} | Advisory | The APU is up to speed. | None. |
| `APU ACCUM LOW`{: .mpd} | Advisory | The accumulator has dropped below 2,600 psi. It stays until the accumulator is full again. | Keep AC power on until it goes out. |
| `APU FAIL`{: .mpd} | Caution | The APU is heavily damaged (more than 85%), or **APU CONT** is **ON** and the APU cannot start: no fuel in the No. 1 tank, or too little accumulator pressure. | Set **APU CONT** to **OFF**. After a failed start, refill the accumulator with the hand pump. |

The APU ON, APU FAIL and ACC LOW lamps on the upper console show the same three states.

If the APU does not start and `APU FAIL`{: .mpd} does not show, check that the batteries are **ON** and that **Fuel Pump** is at **APU BOOST**.

## Hydraulic System

### Main Pumps

The No. 1 and No. 2 hydraulic pumps are driven by the accessory drive. Each gives 3,000 psi while the rotor is above 45% Nr.

| Consumer | Needs |
|---|---|
| Flight controls | At least 1,260 psi from the No. 1 or the No. 2 system. With both below that, the cyclic, collective and pedals stop moving the rotors. |
| Tail rotor servo | At least 1,260 psi from the No. 1 system. If the No. 1 system is lost, the No. 2 system takes over and `T/R SERVO 2 ON`{: .mpd} shows. |
| Stability augmentation, trim, hold modes and flight director | At least 1,260 psi from the No. 2 system, and DC power. |

> With the rotor stopped, both main pumps give no pressure. The pump and servo cautions you see before the start are normal.
{: .note}

### Backup Pump

The backup pump is electric and needs AC power. You do not switch it. It starts by itself:

- when the accumulator falls below 2,600 psi, and runs until the accumulator is full;
- when the No. 1 or the No. 2 pump is below 2,000 psi in flight, or on the ground with the rotor above 85% Nr.

`BACK UP PUMP ON`{: .mpd} shows a few seconds after it starts. While it shows, the three servo cautions are out.

On APU power you will see the servo cautions go out while `BACK UP PUMP ON`{: .mpd} shows, and come back when the accumulator is full and the pump stops. They go out for good when the rotor is turning the main pumps.

> In 0.8.0 the backup pump refills the APU accumulator and clears the servo cautions. It does not move the flight controls: with both main systems lost, the controls stop responding even while `BACK UP PUMP ON`{: .mpd} shows.
{: .caution}

### Not Implemented

> Hydraulic leaks, the leak detection and isolation logic, and a backup pump switch are not implemented in 0.8.0. The hydraulic reservoirs cannot be damaged.
{: .note}

### Cautions and Advisories

| Message | Type | Shown When | What to Do |
|---|---|---|---|
| `HYD PUMP 1 FAIL`{: .mpd}, `HYD PUMP 2 FAIL`{: .mpd} | Caution | That system's pressure is below 2,000 psi. This includes a stopped rotor. | Normal with the rotor stopped. In flight, land as soon as you can. |
| `PRI SERVO 1 FAIL`{: .mpd}, `T/R SERVO 1 FAIL`{: .mpd} | Caution | The No. 1 pressure is below 2,000 psi and the backup pump is not on. The two cautions come and go together. | As for `HYD PUMP 1 FAIL`{: .mpd}. |
| `PRI SERVO 2 FAIL`{: .mpd} | Caution | The No. 2 pressure is below 2,000 psi and the backup pump is not on. | As for `HYD PUMP 2 FAIL`{: .mpd}. |
| `T/R SERVO 2 ON`{: .mpd} | Advisory | The No. 1 pressure is below 1,260 psi while the pumps should be turning, and the No. 2 system still has fluid. | None. The No. 2 system is working the tail rotor. |
| `BACK UP PUMP ON`{: .mpd} | Advisory | The backup pump runs and gives pressure. | None. |

All messages are listed on the [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}) page. The procedures for failures in flight are on the [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}) page.
