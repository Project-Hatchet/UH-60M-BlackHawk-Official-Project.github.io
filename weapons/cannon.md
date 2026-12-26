---
title: M230 Chain Gun
lead: "The 30 mm M230 chain gun carried on the MH-60M DAP's pylons: how it is mounted, how to fire it and what the displays show."
keywords: [m230, cannon, chain gun, 30mm, hedp, dap, pylon, gun, fixed]
seats: [PLT, CPLT]
---

## Description

The M230 is a 30 mm chain gun. On the H-60 it is a pylon store for the MH-60M DAP, not a turret: the gun is fixed to the pylon and points forward, so you aim it with the aircraft.

| | |
| --- | --- |
| Aircraft | MH-60M DAP only |
| Ammunition | 30 mm high explosive dual purpose (HEDP) |
| Rounds | 300 for each gun |
| Rate of Fire | About 550 rounds per minute |
| Name in the Loadout Menu | M230 HEDP [H60] |
| Weapon Name | `M230 HEDP`{: .mpd} |

The left pylon and the right pylon each have their own version of the gun. The default DAP loadout carries one M230 on the left pylon. See [Pylon Loadouts]({{ '/weapons/arming/' | relative_url }}#loadouts).

The HEDP round explodes on impact and also penetrates light armour. Use it against personnel, light vehicles and lightly armoured targets.

> A gun turret that follows a sight is not part of the H-60. The M230 has no slaving to the FLIR or to the helmet, and no burst limiter.
{: .note}

## Operation

The gun belongs to the pilot unless its pylon has been given to the copilot on the [weapon station control page]({{ '/weapons/arming/' | relative_url }}#station-control).

- Hold the fire key for continuous fire. The gun fires as long as the key is held.
- The **Fire Selected Weapon** keybind also fires it while held, when the M230 is the pilot's selected weapon.
- Firing shakes the camera for the crew of the aircraft.

## Engagement Sequence

1. **Weapon**: select `M230 HEDP`{: .mpd} with **Next Weapon** or the base game's next weapon key.
2. **Armed**: set Master Arm to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}#master-arm).
3. **Aim**: point the aircraft at the target. With the gun selected, the helmet display shows a circle at the point the rounds will hit.
4. **Fire**: hold the fire key. Watch the fall of shot and correct with the aircraft.
{: .steps}

## Displays

| Where | What It Shows |
| --- | --- |
| Weapons page | The pylon picture shows `30`{: .mpd} and the rounds left. A red triangle marks it when it is selected. |
| Helmet display | The weapon name and rounds on the left side, and the impact circle. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}). |
| FMS weapons systems page | The gun and its rounds in the pylon list |

There are no gun failure or limit messages. The gun cannot jam or overheat.

## Jettison

**Jettison All Stores** does not drop the M230. The guns stay on the aircraft.

## Fixed Miniguns

The DAP's other guns are two fixed M134 miniguns. See [Door Guns]({{ '/weapons/doorguns/' | relative_url }}#dap-fixed).
