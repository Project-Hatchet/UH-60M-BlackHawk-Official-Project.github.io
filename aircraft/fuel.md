---
title: Fuel System
lead: "The two main tanks and the ERFS tank, how fuel reaches the engines and the APU, the refuelling probe, and the fuel cautions and advisories."
keywords: [fuel, tanks, main tank, ERFS, internal tank, FUEL SYS, DIR, XFD, crossfeed, fuel pump, APU BOOST, boost pump, prime, fuel low, refuelling probe, air-to-air refuelling, external tanks, leak]
seats: [PLT, CPLT]
---

## Description

The fuel system is simulated by BradMick's HeliSim. It has two main tanks and, on some aircraft, the Extended Range Fuel System (ERFS) tank in the cabin.

| Tank | Capacity | Feeds | Fitted |
|---|---|---|---|
| No. 1 main tank | About 1,206 lb (547 kg) | Engine 1 and the APU | Always |
| No. 2 main tank | About 1,206 lb (547 kg) | Engine 2 | Always |
| ERFS tank | About 1,340 lb (608 kg) | Both main tanks | MH-60M, MH-60M DAP and HH-60G/M Pavehawk at spawn. It can be fitted to the others. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}). |

The [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page shows the fuel in each main tank, the ERFS tank (**INT**, only when it is fitted) and the total, in pounds. The fuel page of the [Flight Management System]({{ '/displays/fms/' | relative_url }}) shows the fuel on board, the fuel flow, the time remaining and the range.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-774cf0c2ed.png' | relative_url }}" alt="EICAS fuel display with the two main tanks, the INT tank and the total">

## Controls

| Control | Positions | Function |
|---|---|---|
| NO.1 FUEL SYS, NO.2 FUEL SYS | OFF, DIR, XFD | The fuel selector of each engine. |
| Fuel Pump | OFF, APU BOOST | **APU BOOST** feeds fuel to the APU. |
| NO.1 FUEL BOOST PUMP, NO.2 FUEL BOOST PUMP | OFF, ON | Show the boost pump advisories. They do not change the fuel feed in 0.8.0. |

Either pilot can work them. See the [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}#upper-console).

## Fuel Feed and Crossfeed

Each engine picks its tank with its own **FUEL SYS** lever.

| FUEL SYS | Engine 1 Draws From | Engine 2 Draws From |
|---|---|---|
| DIR | No. 1 tank | No. 2 tank |
| XFD | No. 2 tank | No. 1 tank |
| OFF | Nothing. The engine stops. | Nothing. The engine stops. |

An engine whose selected tank is empty does not start and does not keep running. Set its lever to **XFD** to run it from the other tank.

To run both engines from one tank, set one lever to **DIR** and the other to **XFD**. Use this to balance the tanks, or to use the fuel on the side of a failed engine.

> There is no transfer between the two main tanks in 0.8.0. Crossfeed is the only way to use the fuel in the other tank.
{: .note}

### APU

The APU burns about 175 lb of fuel per hour from the No. 1 tank while it runs. It needs **Fuel Pump** at **APU BOOST**. With the No. 1 tank empty the APU does not start, and `APU FAIL`{: .mpd} shows while **APU CONT** is **ON**.

## ERFS Tank

The ERFS tank has no switch. While it is fitted and holds fuel, it feeds both main tanks by itself, at about 50 lb per minute into each tank that has room. The main tanks stay full until the ERFS tank is empty.

- The **INT** box on the EICAS page shows its fuel.
- The tank can be removed and fitted during a mission, on the MH-60M and MH-60M DAP. See [Removable Parts]({{ '/aircraft/variants/' | relative_url }}#removable-parts).
- When the tank is fitted or removed, the fuel on board is shared again over the tanks that are fitted, at the same fill level.
- The empty tank adds weight, and its fuel adds more.

## Refuelling

The aircraft is refuelled like any Arma vehicle, for example at a fuel truck. The fuel is shared over the fitted tanks in proportion to their size. See [Rearm and Refuel]({{ '/mission/rearm/' | relative_url }}).

### Refuelling Probe

The MH-60M, the MH-60M DAP and the HH-60G/M Pavehawk have a refuelling probe at spawn. It can be removed and fitted like the other [removable parts]({{ '/aircraft/variants/' | relative_url }}#removable-parts).

To extend or retract the probe:

1. Open the fuel page of the FMS. Its title is `PERFORMANCE DATA`{: .mpd}.
2. Press `R1`{: .vab}. The probe takes 5 seconds to move.
{: .steps}

The **PROBE** line on that page reads `NOT INSTALLED`{: .mpd}, `RETRACTED`{: .mpd}, `MOVING`{: .mpd} or `EXTENDED`{: .mpd}.

> The mod does not transfer fuel in the air by itself, and it has no tanker. It marks the aircraft as a hose-type receiver for the USAF Mod's air-to-air refuelling, which uses the probe animation. Any fuel transfer in the air comes from that mod.
{: .note}

## Not Implemented

> External fuel tanks, fuel transfer between the main tanks, fuel dump and fuel leaks are not implemented in 0.8.0. The fuel tanks cannot be damaged.
{: .note}

## Cautions and Advisories

| Message | Type | Shown When | What to Do |
|---|---|---|---|
| `FUEL 1 LOW`{: .mpd} | Caution | The No. 1 main tank holds less than 172 lb (78 kg). | Land soon. Consider **XFD** on engine 1 if the No. 2 tank holds more. |
| `FUEL 2 LOW`{: .mpd} | Caution | The No. 2 main tank holds less than 172 lb (78 kg). | Land soon. Consider **XFD** on engine 2 if the No. 1 tank holds more. |
| `PRIME BST PUMP ON`{: .mpd} | Advisory | **Fuel Pump** is at **APU BOOST**, or an engine starter is turning. | None. |
| `BOOST PUMP 1 ON`{: .mpd}, `BOOST PUMP 2 ON`{: .mpd} | Advisory | That **FUEL BOOST PUMP** switch is **ON**. | None. An engine start does not need them. |

The two fuel low cautions have their own box at the bottom centre of the EICAS page. All messages are listed on the [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}) page.
