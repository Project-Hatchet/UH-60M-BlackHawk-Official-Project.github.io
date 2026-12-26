---
title: Damage and Failures
lead: "What can be damaged on the aircraft, what the crew sees for each damaged part, airframe overstress, and what a repair restores."
keywords: [damage, failure, repair, battle damage, engine, transmission, gearbox, rotor, tail rotor, stabilator, battery, APU, MFD, FLIR, CMWS, overstress, over-g, IVHMS, cautions]
seats: [PLT, CPLT]
---

## Description

Each major part of the aircraft has its own damage. A part is damaged by enemy fire, and for the engines and the drive train also by flying outside the [limits]({{ '/aircraft/engines/' | relative_url }}#limits). Most parts fail when their damage is heavy, at about 85%. The engines, the main transmission and the stabilator degrade in stages and show a caution or an advisory before they fail.

You read damage from three places:

- the cautions and advisories on the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page, and in the CAS window on the ND and TAC pages;
- the **MASTER CAUTION** capsule and the **ENG OUT** and **LOW ROTOR R.P.M.** warning lights on the master warning panel;
- the way the aircraft flies.

> The [IVHMS]({{ '/displays/mfd/ivhms/' | relative_url }}) page does not show damage in 0.8.0. It shows version and mod information for bug reports. A health and damage readout on that page is not implemented yet.
{: .note}

## Powerplant and Drive Train

<div class="table-wrap" markdown="1">

| Component | Effect of Damage | Indication |
|---|---|---|
| Engines (2) | Degrade in stages: chips at 50%, loss of oil from 65%, no oil pressure at 85%, failure at 100%. A damaged engine gets worse while it runs. See [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}#engine-damage-and-failure). | `CHIP ENG 1`{: .mpd}, `ENG 1 OIL PRESS`{: .mpd}, **#1 ENG OUT** light (and the same for engine 2) |
| Nose gearboxes (2) | Damaged only by torque above the one-engine limit. A failed nose gearbox unloads its engine, which overspeeds and is shut down. | **ENG OUT** light |
| Main transmission | Damaged by enemy fire and by torque above the limits. When it fails, the main and tail rotors are no longer driven, the generators and main hydraulic pumps stop, and the engines overspeed. | `MAIN XMSN PRESS`{: .mpd} at 50%, `CHIP MAIN MDL SUMP`{: .mpd} at 75% |
| Intermediate and tail rotor gearboxes | Heavy damage: the tail rotor is no longer driven. | `T/R QUAD FAIL`{: .mpd} at 85% |
| Main rotor | Destroyed: no lift. | |
| Tail rotor | Destroyed: no anti-torque thrust. | `T/R QUAD FAIL`{: .mpd} at 85% |
| APU | Heavy damage (more than 85%): the APU does not run. | `APU FAIL`{: .mpd}, APU FAIL lamp |

</div>

## Electrical and Hydraulic

| Component | Effect of Damage | Indication |
|---|---|---|
| Batteries (2) | Heavy damage (85% or more): that battery gives no power. | None |

The generators, the hydraulic pumps, the hydraulic reservoirs and the backup pump have no damage of their own in 0.8.0. You lose them only through what drives them: the generators and main pumps stop with the rotor or with a failed main transmission. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}).

## Fuel and Airframe

| Component | Effect of Damage | Indication |
|---|---|---|
| Stabilator | From 50% damage it is degraded. At 85% it stops moving and stays where it was. There is no manual stabilator control. | `STAB DEGRADED`{: .mpd} advisory, then `STAB MANUAL MODE`{: .mpd} caution |
| Fuel tanks | Cannot be damaged. There are no fuel leaks in 0.8.0. | |

## Mission Equipment

| Component | Effect of Damage | Indication |
|---|---|---|
| MFDs (4) | Each screen has its own damage. A damaged screen flickers to other pages now and then. A screen with more than 90% damage goes dark and shows cracked glass. | The screen itself |
| FLIR turret | With more than 50% damage the full-screen FLIR picture is grainy. | The FLIR picture |
| Missile warning sensors | With more than 50% damage the ND shows `CMWS FAIL`{: .mpd} in place of the threat symbols. | `CMWS FAIL`{: .mpd} caution |
| Rescue hoist cable | If the cable breaks, the hook is lost and anyone in it falls. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}). | The hook is gone |

## Overstress {#overstress}

HeliSim also damages the airframe when you pull too much g. Above 3.5 g in flight, stress builds up for as long as you hold the load, faster the more g you pull. It does not go away in flight, and each new overstress adds to it faster.

As the stress builds up:

| Stage | What Is Lost |
|---|---|
| First | The stabilator. |
| Next | The vertical fin, and the tail rotor with it. |
| Last | The tail boom, with the fin, the stabilator and the tail rotor. The centre of gravity moves forward. |

At any stage a main rotor blade can also be damaged. The lighter failures put a blade out of track and cause vibration. The worst one separates the blade. A rotor with a blade missing is out of balance, and that damages the main transmission and can throw more blades.

> In 0.8.0 a part lost to overstress is not removed from the 3D model. You notice the loss in how the aircraft flies.
{: .note}

## Warning Lights and Tones

| Indication | On When |
|---|---|
| **MASTER CAUTION** | A new caution has come. Click the capsule to acknowledge. |
| **#1 ENG OUT**, **#2 ENG OUT** | That engine has failed, or it has run and its Ng falls below 63% with its power control lever at **FLY**. |
| **LOW ROTOR R.P.M.** | The rotor turns and Nr is below 95% with an engine running, or below 90% with no engine running. |

In flight, with battery power, a warning tone sounds with the **ENG OUT** and **LOW ROTOR R.P.M.** lights.

What to do for each failure is on the [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}) page.

## Repair

Repairing the aircraft with ACE, Zeus or a script restores the systems along with the damage:

- a repaired battery comes back fully charged, and the APU accumulator comes back full;
- a repaired engine's chips, oil pressure, overspeed and failure states are cleared, and it can be started again;
- the nose gearboxes are replaced;
- a full repair, with no damage left anywhere, restores what was lost to overstress.

A lost hoist hook is not restored by a repair. Use the ACE interaction **Repair Hoist Hook** at the hoist, from outside the aircraft.
