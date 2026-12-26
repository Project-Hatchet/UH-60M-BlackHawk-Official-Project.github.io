---
title: Survivability
lead: "The countermeasure flares and the threat warning that the H-60 has in 0.8.0, where they are displayed, and what is not implemented."
keywords: [ase, survivability, countermeasures, flares, cmws, missile warning, radar warning, threat, flare low, flare out, cmws fail, chaff, jammer]
seats: [PLT, CPLT]
---

> Most aircraft survivability equipment is not implemented yet in 0.8.0. There is no ASE control page, no automatic flare dispensing, no flare programs, no chaff and no radar or IR jammer. The `ASE`{: .mpd} label on the FMS mission systems page has no function. What exists is described below.
{: .note}

## Equipment

| | Military H-60s | S-70i |
| --- | --- | --- |
| Countermeasure flares | 60 | 60 |
| Lock warning | Yes | No |
| Missile warning | Yes | No |
| Threat symbols on the ND | Yes | Yes |
| Chaff, radar jammer, IR jammer | No | No |

The S-70i is a civilian aircraft and has no lock or missile warning.

## Warning Receivers {#warning}

The warnings use the base game's systems. The military aircraft detect:

- a radar, laser or infrared lock on the aircraft; and
- a missile launched at the aircraft.

The base game gives its usual lock and incoming missile warnings. The mod adds no warning tones or voice messages of its own.

### Threat Symbols on the Navigation Display

The Navigation Display shows threats around the aircraft out to 4 km. Press `T2`{: .vab} `DISPLAY`{: .mpd} on the ND to choose the `ALL`{: .mpd} or the `CMWS`{: .mpd} mode. See [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}).

| Symbol | Meaning |
| --- | --- |
| White square with a triangle inside | A radar that is switched on |
| The same symbol in blue | A friendly radar |
| The symbol on a yellow background | A radar that tracks your aircraft |
| The symbol on a red background | A radar that is locked on your aircraft |
| Red square with a red **M** | A missile in flight |

## Countermeasures {#countermeasures}

Every aircraft carries 60 flares.

- Release flares with the base game's countermeasures key. The pilot releases them.
- Flares are released by hand only. Nothing releases them for you when a missile is launched.
- Master Arm does not affect the flares.

| Where | What It Shows |
| --- | --- |
| Weapons page (MH-60M DAP) | `CM`{: .mpd} with the number of flares remaining |
| FMS weapons systems page | The countermeasures and the number remaining |

## Cautions and Advisories

| Message | Meaning |
| --- | --- |
| `CMWS FAIL`{: .mpd} | The warning sensors are more than 50 % damaged. The ND shows `CMWS FAIL`{: .mpd} in place of the threat symbols. It goes out when the damage is repaired. |
| `FLARE LOW`{: .mpd} | Fewer than 30 flares are left |
| `FLARE OUT`{: .mpd} | No flares are left |

See [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}).

## Damage

The warning sensors are in the nose and the tail. Each can be damaged on its own, and damage to either one counts towards `CMWS FAIL`{: .mpd}. See [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).
