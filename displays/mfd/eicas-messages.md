---
title: EICAS Warnings, Cautions and Advisories
lead: Every warning light, caution and advisory the aircraft can show in 0.8.0, with its box, its cause and what clears it.
keywords: [eicas, warnings, cautions, advisories, caution list, cas messages, master caution, eng out, low rotor, message list]
seats: [PLT, CPLT]
---

This page lists every message of the Caution/Advisory System. The [EICAS Page]({{ '/displays/mfd/eicas/' | relative_url }}) explains the boxes, the colours, paging and `MASTER CAUTION`{: .mpd}.

There are three kinds of indication:

- A **warning** is a red light on the master warning panel, not a message on the EICAS. There are three: the two `ENG OUT`{: .mpd} lights and `LOW ROTOR R.P.M.`{: .mpd}
- A **caution** is yellow. A new caution is black on a yellow bar and lights the `MASTER CAUTION`{: .mpd} capsule. Click the capsule to acknowledge it.
- An **advisory** is white. It does not light `MASTER CAUTION`{: .mpd} and needs no acknowledgement.

A message clears by itself when its cause is gone, unless the table says something else. What to do about a failure is in [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}). How the aircraft gets damaged is in [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).

## Warnings

| Light | On When |
| --- | --- |
| #1 ENG OUT | Engine 1 has failed, or it has run and its NG falls below 63 % with its power control lever at FLY |
| #2 ENG OUT | The same for engine 2 |
| LOW ROTOR R.P.M. | The rotor turns and NR is below 95 % with an engine running, or below 90 % with no engine running |

In flight, with battery power, a warning tone sounds together with these lights.

## Cautions

The **Box** column gives the box where the caution belongs. When that box is full, its oldest cautions move to the lower right box.

### Upper Left and Upper Right Boxes

<div class="table-wrap" markdown="1">

| Message | Box | Shown When | Clears When |
| --- | --- | --- | --- |
| GEN 1 FAIL | Upper left | The No. 1 generator gives no power. Its switch is off, or the rotor does not turn fast enough to drive it. | The generator gives power |
| GEN 2 FAIL | Upper right | The same for the No. 2 generator | The generator gives power |
| HYD PUMP 1 FAIL | Upper left | The No. 1 hydraulic pressure is below 2,000 psi. This includes a stopped rotor. | The pressure is 2,000 psi or more |
| HYD PUMP 2 FAIL | Upper right | The No. 2 hydraulic pressure is below 2,000 psi. This includes a stopped rotor. | The pressure is 2,000 psi or more |

</div>

### Middle Left Box

| Message | Shown When | Clears When |
| --- | --- | --- |
| CHIP ENG 1 | Engine 1 is damaged and metal chips are found in its oil | The aircraft is repaired |
| ENG 1 OIL PRESS | The oil pressure of engine 1 is low while the engine runs or has failed, with its power control lever out of OFF | The aircraft is repaired |
| ENG 1 STARTER ON | Engine 1 is starting | The start ends |
| PRI SERVO 1 FAIL | The No. 1 hydraulic pressure is below 2,000 psi and the backup pump is not on | The pressure returns, or the backup pump comes on |
| T/R SERVO 1 FAIL | The same condition as PRI SERVO 1 FAIL. The two cautions come and go together. | The pressure returns, or the backup pump comes on |
| T/R QUAD FAIL | The intermediate gearbox, the tail rotor gearbox or the tail rotor is heavily damaged (85 % or more) | The damage is repaired |

### Middle Right Box

| Message | Shown When | Clears When |
| --- | --- | --- |
| CHIP ENG 2 | Engine 2 is damaged and metal chips are found in its oil | The aircraft is repaired |
| ENG 2 OIL PRESS | The oil pressure of engine 2 is low while the engine runs or has failed, with its power control lever out of OFF | The aircraft is repaired |
| ENG 2 STARTER ON | Engine 2 is starting | The start ends |
| PRI SERVO 2 FAIL | The No. 2 hydraulic pressure is below 2,000 psi and the backup pump is not on | The pressure returns, or the backup pump comes on |
| MAIN XMSN PRESS | The main transmission is damaged (50 % or more) | The damage is repaired |
| CHIP MAIN MDL SUMP | The main transmission is badly damaged (75 % or more) | The damage is repaired |
| APU FAIL | The APU is heavily damaged (more than 85 %), or APU CONT is on and the APU cannot start: it has no fuel, or the APU accumulator pressure is too low | After a failed start: APU CONT is switched off |

### Lower Centre Box

| Message | Shown When | Clears When |
| --- | --- | --- |
| FUEL 1 LOW | The No. 1 main tank holds less than 172 lb (78 kg) | The tank holds more |
| FUEL 2 LOW | The No. 2 main tank holds less than 172 lb (78 kg) | The tank holds more |

### Lower Right Box

| Message | Shown When | Clears When |
| --- | --- | --- |
| STBY INST NOT ARMD | The STBY INST switch is not at ARM | The switch is at ARM |
| STAB MANUAL MODE | The stabilator is heavily damaged (85 % or more) and no longer moves automatically | The damage is repaired |
| CMWS FAIL | The missile warning sensors are damaged (more than 50 %). The ND shows CMWS FAIL in place of the threat symbols. | The damage is repaired |

## Advisories

All advisories are in the lower left box.

| Message | Shown When | Clears When |
| --- | --- | --- |
| WOW | The aircraft is on the ground (weight on wheels) | The aircraft is in the air |
| PARKING BRAKE ON | The parking brake is set | The parking brake is released |
| ROTOR BRAKE ON | The rotor brake is on | The rotor brake is off |
| APU ON | The APU runs | The APU stops |
| APU GEN ON | The APU generator gives power | The APU generator gives no power |
| APU ACCUM LOW | The APU accumulator pressure has dropped below 2,600 psi | The accumulator is full again. The backup pump stops at the same moment. |
| BACK UP PUMP ON | The backup hydraulic pump runs and gives pressure | The pump stops |
| PRIME BST PUMP ON | The FUEL PUMP switch is at APU BOOST, or an engine starter is turning | Neither is true |
| BOOST PUMP 1 ON | The NO.1 FUEL BOOST PUMP switch is ON | The switch is OFF |
| BOOST PUMP 2 ON | The NO.2 FUEL BOOST PUMP switch is ON | The switch is OFF |
| T/R SERVO 2 ON | The No. 1 hydraulic pressure is below 1,260 psi while the pumps should be turning (in flight, or with the rotor driving the accessories), and the No. 2 system still has fluid | The No. 1 pressure returns |
| STAB DEGRADED | The stabilator is damaged (50 % or more, less than 85 %) | The damage is repaired. Heavier damage replaces it with the STAB MANUAL MODE caution. |
| FLARE LOW | Fewer than 30 flares are left | The flares are reloaded, or none are left |
| FLARE OUT | No flares are left | The flares are reloaded |
| LANDING LIGHT ON | The landing light is on | The landing light is off |
| LRD LASE DES | The laser designator is on | The laser is off |
| NEW JVMF MSG | A new JVMF message has arrived | You open the JVMF page |
| NEW JVMF REPLY | A JVMF reply has arrived | You open the JVMF page |

The systems behind these messages are described in [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}), [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}), [Fuel System]({{ '/aircraft/fuel/' | relative_url }}), [Survivability]({{ '/weapons/ase/' | relative_url }}) and [Laser]({{ '/targeting/laser/' | relative_url }}).

## Messages Removed in 0.8.0

These messages from older versions no longer exist:

| Old Message | Now |
| --- | --- |
| HULL INTEGRITY CRIT | Removed |
| LEFT STN HANG, RIGHT STN HANG | Removed. A hung station still shows a red cross on the FLIR weapons page. |
| FLIR FAIL | Removed. A damaged FLIR shows on the FLIR page itself. |
| MFD BUS ERR | Removed. A damaged MFD shows on the screen itself. |
| EGI FAIL | Removed |

These messages have a new text:

| Old Text | Text in 0.8.0 |
| --- | --- |
| MAIN XMSN PRES | MAIN XMSN PRESS |
| STAB FAIL | STAB MANUAL MODE |
| PARKING BRAKE | PARKING BRAKE ON |
| BACKUP PUMP ON | BACK UP PUMP ON |

`ROTOR BRAKE ON`{: .mpd} was a caution in older versions. It is an advisory in 0.8.0.
