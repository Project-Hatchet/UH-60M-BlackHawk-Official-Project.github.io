---
title: Engines and Rotor
lead: "The two T700 engines as the mod models them, their controls and limits, the drive train, the rotor and the rotor brake, and the cautions for each."
keywords: [engine, T700, turboshaft, power control lever, PCL, starter, ignition, Ng, Np, Nr, TGT, torque, limits, overspeed, TGT limiter, hot start, rotor, rotor brake, low rotor, engine out, transmission, gearbox, chips, oil pressure]
seats: [PLT, CPLT]
---

## Engines

The H-60 has two turboshaft engines. BradMick's HeliSim simulates each one as a gas turbine: a gas generator (Ng), a power turbine (Np) and the turbine gas temperature (TGT) between them. The two engines drive the main and tail rotors through the drive train, and share the load. One engine can keep the aircraft flying at lower weight and power.

The values on the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page come from this simulation.

| Gauge | Meaning | Unit |
| --- | --- | --- |
| NG | Gas generator speed | Percent |
| TGT | Turbine gas temperature | Degrees Celsius |
| Q | Torque | Percent |
| NP | Power turbine speed | Percent |
| NR | Main rotor speed | Percent |

## Engine Controls

Either pilot can work these. They are on the [engine control quadrant]({{ '/aircraft/cockpit/' | relative_url }}#engine-control-quadrant) and the instrument panel.

| Control | Positions | Function |
|---|---|---|
| NO.1 ENG PCL, NO.2 ENG PCL | OFF, IDLE, FLY | The power control lever of each engine. **OFF** stops the engine. **IDLE** lets fuel in during a start and holds the engine at about 68% Ng. **FLY** brings the engine up to 100% Np. |
| NO.1 Engine Starter, NO.2 Engine Starter | Push button | Engages the starter. One press is enough. |
| Engine Ignition | OFF, ON | The ignition key. One key serves both engines. |
| NO.1 FUEL SYS, NO.2 FUEL SYS | OFF, DIR, XFD | The fuel selector of each engine. See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}). |
| AIR SCE | ENG, OFF, APU | The bleed air source for the starters. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}#bleed-air). |

### Power Control Levers

- A lever takes 8 seconds to travel from **IDLE** to **FLY**, and the engine speeds up with it. Every other move is immediate.
- Set either lever to **FLY** and the other follows it, as long as its engine is running at idle.
- A lever does not go to **FLY** while the **Rotor Brake** is **ON**.
- A lever does not go to **FLY** while the other engine is still starting.

### Starters and Ignition

A starter turns its engine only with bleed air and with **Engine Ignition** at **ON**. If the bleed air is lost, the start stops.

| Stage | What Happens |
|---|---|
| Starter engaged | `ENG 1 STARTER ON`{: .mpd} or `ENG 2 STARTER ON`{: .mpd} shows. The starter alone takes Ng to about 25%. |
| Lever to **IDLE** | Fuel comes in once Ng is above 23%. TGT rises, then falls back as the engine speeds up. |
| 52% Ng | The starter cuts out and the caution goes out. |
| Idle | The engine settles at about 68% Ng. From starter to idle takes roughly half a minute. |

With the lever left at **OFF**, Ng holds near 25% and TGT does not rise.

To stop a starter that is turning an engine, set **AIR SCE** to **OFF**.

An engine needs fuel. With its **FUEL SYS** lever at **OFF**, or its tank empty, it does not start and does not keep running.

The full procedure is on the [Startup]({{ '/flying/startup/' | relative_url }}) page.

## Limits

An engine that is held outside a limit takes damage. Some limits allow a time before the damage starts. The damage builds up for as long as you stay above the limit, and it does not go away in flight.

### Ng

| Ng | Limit |
|---|---|
| Up to 105% | Normal |
| 105 to 106% | 12 seconds |
| Above 106% | Damage at once |
| 110% | Overspeed protection shuts the engine down |

### Np

| Np | Limit |
|---|---|
| Up to 105% | Normal |
| 105 to 107% | 12 seconds |
| Above 107% | Damage at once |
| 119.6% | Overspeed protection shuts the engine down |

### TGT

| TGT | Two Engines | One Engine |
|---|---|---|
| Up to 793 °C | Normal | Normal |
| 793 to 846 °C | 30 minutes | 30 minutes |
| 846 to 879 °C | 10 minutes | 10 minutes |
| 879 to 903 °C | Damage at once | 2.5 minutes |
| 903 to 949 °C | Damage at once | 12 seconds |
| Above 949 °C | Damage at once | Damage at once |

The engine limits its own TGT. With both engines running it holds TGT at 879 °C. With one engine running it holds 903 °C. When an engine is on its limiter it gives no more power, and the rotor speed droops if you ask for more.

> A TGT above 851 °C while the engine is starting damages it. An engine that was running a moment ago is still hot, and starts hotter than a cold one.
{: .warning}

### Torque

The torque limit depends on the airspeed and on the number of engines that give power.

| Condition | Continuous Limit | Above It |
| --- | --- | --- |
| Two engines, 80 knots or less | 120% | 10 seconds, then damage |
| Two engines, above 80 knots | 100% | 10 seconds, then damage |
| One engine | 135% | 10 seconds, then damage |
| Any | 144% maximum | Damage at once |

Torque above the limit damages the drive train, not the engine. See [Drive Train](#drive-train).

### Not Implemented

> Engine and inlet anti-ice, the engine control lockout and the engine oil temperature and pressure gauges are not implemented in 0.8.0. The **T** and **P** outlines on the EICAS page show no value.
{: .note}

## Engine Damage and Failure

Engine damage comes from enemy fire and from exceeding the limits. A damaged engine gets worse by itself while it runs.

| Engine Damage | Effect |
|---|---|
| Above 25% | The damage grows slowly while the engine runs. |
| 50% | Metal chips: `CHIP ENG 1`{: .mpd} or `CHIP ENG 2`{: .mpd}. |
| Above 65% | The engine loses oil. `ENG 1 OIL PRESS`{: .mpd} or `ENG 2 OIL PRESS`{: .mpd} shows when the pressure is low. |
| 85% | No oil pressure. The engine wears quickly. |
| 100% | The engine fails. The **ENG OUT** warning light comes on. |

An engine that was shut down by its overspeed protection cannot be started again until the aircraft is repaired.

A repair clears the chips, oil pressure, overspeed and failure states, and the engine can be started again.

### Engine Out Warning

Each pilot's master warning panel has a **#1 ENG OUT** and a **#2 ENG OUT** light. A light is on when that engine has failed, or when it has run and its Ng falls below 63% with its power control lever at **FLY**.

On the EICAS page a red cross covers the gauges of an engine while its Ng is below 55%. You see both crosses before engine start.

In flight, with battery power, a warning tone sounds together with the light.

## Drive Train {#drive-train}

| Component | What It Does | When It Fails |
|---|---|---|
| Nose gearboxes | One for each engine. It takes the engine's torque into the main transmission. It is damaged by torque above the one-engine limit. | Its engine is unloaded, overspeeds and is shut down by its overspeed protection. |
| Main transmission | Drives the main rotor, the tail drive, the generators and the main hydraulic pumps. It is damaged by enemy fire and by torque above the limits. | The main and tail rotors are no longer driven, and the engines overspeed. |
| Intermediate and tail rotor gearboxes | Carry the tail drive to the tail rotor. | The tail rotor is no longer driven. |

| Message | Type | Shown When |
|---|---|---|
| `MAIN XMSN PRESS`{: .mpd} | Caution | The main transmission is damaged (50% or more). |
| `CHIP MAIN MDL SUMP`{: .mpd} | Caution | The main transmission is badly damaged (75% or more). |
| `T/R QUAD FAIL`{: .mpd} | Caution | The intermediate gearbox, the tail rotor gearbox or the tail rotor is heavily damaged (85% or more). |

The transmission oil temperature and pressure outlines (**XMSN**) on the EICAS page show no value in 0.8.0.

## Rotor

Normal rotor speed is 100% Nr with both power control levers at **FLY**. The engines hold it there by themselves as you move the collective.

| Indication | Engine Running | No Engine Running |
|---|---|---|
| NR bar green | 95 to 101% | Up to 105% |
| NR bar yellow | 91 to 95%, and 101 to 107% | 105 to 110% |
| NR bar red | 91% or less, and above 107% | Above 110% |
| **LOW ROTOR R.P.M.** light | Below 95% | Below 90% |

The **LOW ROTOR R.P.M.** light is on only while the rotor turns. In flight, with battery power, a warning tone sounds with it. During the start it stays lit until Nr passes 95%.

How the rotor behaves in flight, including autorotation, is on the [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}) page.

## Rotor Brake

<img src="{{ '/images/uh60m/guides-engine-startup-rotor-brake-auto-start-and-cold-start-panel-485b7c7b8c.png' | relative_url }}" alt="The rotor brake lever above the upper console">

The **Rotor Brake** lever sits above the upper console. It has two positions, **OFF** and **ON**. `ROTOR BRAKE ON`{: .mpd} shows on the EICAS while it is on.

- Below 50% Nr, the brake slows the rotor to a stop. From 50% this takes up to about 23 seconds.
- Above 50% Nr, the brake does nothing. The lever moves and the advisory shows, but the rotor is not slowed.
- With the brake **ON**, an **ENG PCL** does not go to **FLY**. Set the brake **OFF** first.

Use the brake after shutdown to stop the rotor, then set it **OFF** again.

## Cautions and Advisories

| Message | Type | Shown When | What to Do |
|---|---|---|---|
| `ENG 1 STARTER ON`{: .mpd}, `ENG 2 STARTER ON`{: .mpd} | Caution | That engine is starting. | Normal during a start. It goes out at 52% Ng. |
| `CHIP ENG 1`{: .mpd}, `CHIP ENG 2`{: .mpd} | Caution | That engine is damaged and metal chips are found in its oil. | Reduce power on that engine when you can. It clears when the aircraft is repaired. |
| `ENG 1 OIL PRESS`{: .mpd}, `ENG 2 OIL PRESS`{: .mpd} | Caution | That engine's oil pressure is low while it runs or has failed, with its power control lever out of **OFF**. | Expect the engine to fail. It clears when the aircraft is repaired. |
| `MAIN XMSN PRESS`{: .mpd}, `CHIP MAIN MDL SUMP`{: .mpd} | Caution | The main transmission is damaged. | Land as soon as you can. |
| `T/R QUAD FAIL`{: .mpd} | Caution | The tail drive or the tail rotor is heavily damaged. | See [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}). |
| `ROTOR BRAKE ON`{: .mpd} | Advisory | The rotor brake is on. | Set it **OFF** before you set a lever to **FLY**. |

Engine failure and low rotor speed are not EICAS messages. They have their own lights on the master warning panel. All messages are listed on the [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}) page.
