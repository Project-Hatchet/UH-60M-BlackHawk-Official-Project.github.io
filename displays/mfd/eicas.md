---
title: EICAS Page
lead: The Engine Instrument Caution/Advisory System page shows the engine, rotor and fuel gauges and lists every caution and advisory.
keywords: [eicas, engine gauges, torque, tgt, ng, np, nr, fuel, cautions, advisories, master caution, cas window, test]
seats: [PLT, CPLT]
---

Press `B3`{: .vab} (`EICAS`{: .mpd}) on any MFD to open the Engine Instrument Caution/Advisory System page. MFD 2 and MFD 3 show it when you enter the aircraft.

The page has two parts:

- the gauges for the engines, the rotor and the fuel,
- seven boxes that list the cautions and advisories.

The engine, rotor, fuel, hydraulic and electrical values come from the [HeliSim flight model]({{ '/flying/flight-model/' | relative_url }}).

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `T3`{: .vab} | `TEST`{: .mpd} | Fills every caution and advisory box with test text while held. See [TEST Key](#test-key). |
| `T4`{: .vab} | `CCFS`{: .mpd} | Opens the [CCFS]({{ '/displays/mfd/ccfs/' | relative_url }}). On MFD 2 and MFD 3 only. |
| `L5`{: .vab}, `L6`{: .vab} | Arrows | Page up and page down in the advisory box. Only while the box has more than one page. |
| `R5`{: .vab}, `R6`{: .vab} | Arrows | Page up and page down in the lower right caution box. Only while the box has more than one page. |
| `B4`{: .vab} | `IVHMS`{: .mpd} | Opens the [IVHMS Page]({{ '/displays/mfd/ivhms/' | relative_url }}) |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | The [page keys]({{ '/displays/mfd/' | relative_url }}#page-keys) |

## Engine and Rotor Indications

The gauges are in a row across the page. Engine 1 is on the left, engine 2 is on the right, and the rotor is in the middle. Each gauge is a bar with its value above it.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-063c1be1d4.png' | relative_url }}" alt="EICAS gauges of engine 1: NG, TGT and Q">

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-4408486796.png' | relative_url }}" alt="EICAS gauges NP1, NR and NP2">

| Gauge | Meaning | Unit |
| --- | --- | --- |
| NG | Gas generator speed of the engine | Percent |
| TGT | Turbine gas temperature of the engine | Degrees Celsius |
| Q | Torque of the engine | Percent |
| NP1, NP2 | Power turbine speed of engine 1 and engine 2 | Percent |
| NR | Main rotor speed | Percent |

> The page also has outlines for the engine oil temperature and pressure (`T`{: .mpd} and `P`{: .mpd}) and for the transmission oil temperature and pressure (`XMSN`{: .mpd}). These gauges are not implemented yet in 0.8.0 and show no value.
{: .note}

### Bar Colours

A bar is green in its normal range, yellow outside it and red beyond the maximum.

| Gauge | Green | Yellow | Red |
| --- | --- | --- | --- |
| NG | Up to 105 | 105 to 106 | Above 106 |
| TGT | Up to 793 | 793 to 949 | Above 949 |
| Q | Up to the continuous limit (see below) | From the continuous limit to 144 | Above 144 |
| NP1, NP2 | 95 to 101 | 91 to 95, and 101 to 107 | 91 or less, and above 107 |
| NR, an engine running | 95 to 101 | 91 to 95, and 101 to 107 | 91 or less, and above 107 |
| NR, no engine running | Up to 105 | 105 to 110 | Above 110 |

The engines and their limits are described in [Engines and Rotor]({{ '/aircraft/engines/' | relative_url }}).

### Torque Limits

The continuous torque limit depends on the airspeed and on the number of engines that give power. The Q bars turn yellow above the limit that applies now.

| Condition | Continuous Limit |
| --- | --- |
| Two engines, 80 knots or less | 120 % |
| Two engines, above 80 knots | 100 % |
| One engine | 135 % |

The maximum is 144 % in every condition.

### Engine Out

A red cross covers the gauges of an engine while its NG is below 55 %. You see both crosses before engine start.

## Fuel

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-774cf0c2ed.png' | relative_url }}" alt="EICAS fuel display with the two main tanks, the INT tank and the total">

All fuel values are in pounds.

| Item | Meaning |
| --- | --- |
| `MAIN FUEL`{: .mpd} bars | The No. 1 and No. 2 main tanks. The number under each bar is the fuel in that tank. A full tank holds about 1,206 lb. |
| `INT`{: .mpd} | The fuel in the ERFS tank. This box shows only when the ERFS tank is installed. |
| `TOTAL`{: .mpd} | The fuel in the two main tanks plus the ERFS tank. |

See [Fuel System]({{ '/aircraft/fuel/' | relative_url }}).

## Caution and Advisory Boxes

Cautions and advisories are drawn in seven boxes. Every crew member sees the same messages.

| Box | Lines | What It Lists |
| --- | --- | --- |
| Upper left | 3 | Cautions for the No. 1 generator and the No. 1 hydraulic pump |
| Upper right | 3 | Cautions for the No. 2 generator and the No. 2 hydraulic pump |
| Middle left | 6 | Cautions for engine 1, the No. 1 servo stage and the tail rotor |
| Middle right | 6 | Cautions for engine 2, the No. 2 servo stage, the main transmission and the APU |
| Lower centre | 2 | Fuel low cautions |
| Lower left | 6 | Advisories |
| Lower right | 6 | Other cautions, and cautions that do not fit in their own box |

How the boxes work:

- A box lists its active messages from the top, with the newest first. There are no fixed lines.
- When a caution box is full, its oldest cautions move to the lower right box.
- A message leaves the box when its cause is gone.

The full list of messages is on the page [EICAS Warnings, Cautions and Advisories]({{ '/displays/mfd/eicas-messages/' | relative_url }}).

### Colours

| Message | How It Looks |
| --- | --- |
| New caution (not acknowledged) | Black text on a yellow bar |
| Acknowledged caution | Yellow text |
| Advisory | White text |

New cautions are always above acknowledged cautions in a box.

### Paging

The two lower boxes show six lines at a time. When a box has more than six messages:

- arrows show at the box and the text `PAGE n OF N`{: .mpd} shows under it,
- two bezel keys beside the box turn the page.

| Box | Page Up | Page Down |
| --- | --- | --- |
| Lower left (advisories) | `L5`{: .vab} | `L6`{: .vab} |
| Lower right (cautions) | `R5`{: .vab} | `R6`{: .vab} |

The paging keys work only while the box has more than one page. A new message brings its box back to the first page. Paging changes only your own screens.

### TEST Key

Hold `T3`{: .vab} (`TEST`{: .mpd}) to fill every line of every box with test text. Release the key to return to the real messages. The test shows only on the screens of the crew member who holds the key.

## MASTER CAUTION

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-500a5fb6a1.png' | relative_url }}" alt="Master warning panel with the ENG OUT, MASTER CAUTION and LOW ROTOR RPM lights">

Each pilot has a master warning panel above the outboard MFD (MFD 1 and MFD 4). The `MASTER CAUTION`{: .mpd} capsule lights when a new caution comes. Advisories do not light it.

Click the capsule to acknowledge:

- Only cautions that have been showing for two seconds or more are acknowledged. Their text changes from black on yellow to yellow.
- A newer caution stays black on yellow and the capsule stays lit. Press again after two seconds.
- The capsule goes out when no unacknowledged caution is left.
- Either pilot can acknowledge, and it counts for the whole crew.
- An acknowledged caution stays acknowledged when another pilot takes over the aircraft.

Many cautions are active before engine start, for example the generator and hydraulic pump cautions. This is normal. They go out as the systems come on during the [Start-Up]({{ '/flying/startup/' | relative_url }}).

### Warning Lights

The same panel has three warning lights.

| Light | On When |
| --- | --- |
| #1 ENG OUT, #2 ENG OUT | That engine has failed, or it has run and its NG falls below 63 % with its power control lever at FLY |
| LOW ROTOR R.P.M. | The rotor turns and NR is below 95 % with an engine running, or below 90 % with no engine running |

In flight, with battery power, a warning tone sounds together with these lights. What to do when they come on is in [Emergency Procedures]({{ '/flying/emergency/' | relative_url }}).

## CAS Window on the ND and TAC Pages {#cas-window}

<img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-bec05947b8.png' | relative_url }}" alt="CAS window in the lower right corner of the TAC and ND pages">

When a new caution or advisory comes, a CAS window opens in the lower right corner of the [ND]({{ '/displays/mfd/nd/' | relative_url }}) and of the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}).

- The window lists what the EICAS boxes hold: cautions at the top, then advisories, with the newest first in each group.
- It shows the first six lines. Open the EICAS page to see everything.
- The colours are the same as on the EICAS page.
- Press `R3`{: .vab} (`CNCL`{: .mpd}) to close the window. It opens again with the next new message.
- The window closes by itself when no caution and no advisory is active.

While the window is open, `R3`{: .vab} closes it and the other right-side keys of the page do not work. On the ND page these are the two waypoint keys. On the TAC page these are the `CHART>`{: .mpd} and `MAP`{: .mpd} keys.

`PAGE`{: .mpd} on the window is not simulated.
