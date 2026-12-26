---
title: AGM-114 Hellfire
lead: "The laser-guided AGM-114K and AGM-114N on the MH-60M DAP: missile types, channels, trajectories and the launch procedures."
keywords: [hellfire, agm-114, agm-114k, agm-114n, missile, laser, sal, pri chan, alt chan, traj, trajectory, lo, dir, hi, hf tof, channel, code, fire missile]
seats: [PLT, CPLT]
---

## Types

| Missile | Guidance | Name in the Loadout Menu |
| --- | --- | --- |
| AGM-114K | Laser | 4x AGM-114K [H60] |
| AGM-114N | Laser | 4x AGM-114N [H60] |

Only the MH-60M DAP carries the Hellfire. A rack holds four missiles and goes on either pylon. See [Pylon Loadouts]({{ '/weapons/arming/' | relative_url }}#loadouts).

Both missiles are guided by laser only. They use the ACE missile guidance, so ACE must have missile guidance switched on in its settings.

> Radar-guided Hellfires are not part of the H-60 in 0.8.0. Both missiles need a laser spot.
{: .note}

## Missile Settings {#settings}

Open the weapons page: on the FLIR page press `T1`{: .vab} `WPNS MENU`{: .mpd}. With a missile selected, the right side of the page shows three settings. Press the key beside each to change it.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cbdb6becdd.png' | relative_url }}" alt="Weapons page with the pylon picture and the PRI CHAN, ALT CHAN, TRAJ and WPN CTRL keys">

| Key | Setting | Meaning |
| --- | --- | --- |
| `R1`{: .vab} | `PRI CHAN`{: .mpd} | The priority channel. The missile flies to the laser spot that carries this channel's code. |
| `R2`{: .vab} | `ALT CHAN`{: .mpd} | The alternate channel. It only holds a second channel ready to swap with `PRI CHAN`{: .mpd}. Missiles do not use it in 0.8.0. |
| `R3`{: .vab} | `TRAJ`{: .mpd} | The launch trajectory |

`PRI CHAN`{: .mpd} and `ALT CHAN`{: .mpd} never hold the same channel: if you step one onto the other's channel, they swap.

### Laser Codes

There are six channels. Each channel is one laser code.

| Channel | A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- | --- |
| Code | 1111 | 1112 | 1113 | 1114 | 1115 | 1116 |

All channels start on A. The designator's own channel, `LRFD CHAN`{: .mpd}, is set on the laser page. See [Laser]({{ '/targeting/laser/' | relative_url }}#codes).

### Trajectory {#trajectory}

`TRAJ`{: .mpd} steps through three launch trajectories. The setting is shared by the whole aircraft.

| Setting | Flight Path |
| --- | --- |
| `LO`{: .mpd} | A low climb after launch |
| `DIR`{: .mpd} | Direct. This is the default. |
| `HI`{: .mpd} | A high climb after launch |

## Guidance

- The missile does not lock before launch. It looks for the laser spot in flight.
- Its seeker sees a spot out to 8 km.
- The missile takes the `PRI CHAN`{: .mpd} code at the moment of launch.
- The missile does not remember where the spot was. Keep the laser on until impact.

## Engagement Sequence {#engagement}

### Firing at Your Own Laser Spot

1. Deploy the FLIR and put it on the target. See [FLIR]({{ '/targeting/flir/' | relative_url }}).
2. Set Master Arm to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}#master-arm).
3. On the FLIR page press `T6`{: .vab} `LSR MENU`{: .mpd}. Check that `LRFD CHAN`{: .mpd} is the channel you want.
4. Press `T1`{: .vab} `WPNS MENU`{: .mpd}. Set `PRI CHAN`{: .mpd} to the same channel.
5. Point the aircraft towards the target.
6. Switch the laser on with **Fire Laser [TOGGLE]** or hold **Fire Laser [HOLD]**.
7. Select the Hellfire and fire, or press **Fire Missile**.
8. Keep the laser on the target until the missile hits.
{: .steps}

**Fire Missile** fires a missile without selecting it. It picks the AGM-114K first, then the AGM-114N, then the APKWS, and leaves your selected weapon and fire mode as they were.

### Firing at Another Unit's Laser Spot

1. Agree the laser code with the unit that designates.
2. Set `PRI CHAN`{: .mpd} to that code. Leave your own laser off.
3. To see the target, set `LST CHAN`{: .mpd} to the same code and select an LST mode. The FLIR locks on the spot when the tracker finds it. See [Laser]({{ '/targeting/laser/' | relative_url }}#lst).
4. Set Master Arm to arm, point the aircraft towards the target and fire.
{: .steps}

## Displays

| Where | What It Shows |
| --- | --- |
| Weapons page | A Hellfire rack shows one missile shape for each missile left. A red triangle marks the selected weapon. |
| FLIR page | After a launch at a point the FLIR is locked on, the text line shows `HF TOF`{: .mpd} and the seconds to impact. This is an estimate from the range at launch. |
| Helmet display | With a missile selected, the weapon name and rounds, and corner brackets as an aiming mark ahead of the aircraft. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}). |

Launching a Hellfire shakes the camera for the crew of the aircraft.

## Jettison

**Jettison All Stores** drops the Hellfire racks with the missiles on them. See [Jettison]({{ '/weapons/arming/' | relative_url }}#jettison).
