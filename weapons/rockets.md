---
title: Hydra 70 Rockets
lead: "The 70 mm Hydra rockets and the laser-guided APKWS on the MH-60M DAP: warheads, fire modes, the self-setting flechette and smoke rockets, and the engagement sequence."
keywords: [rockets, hydra, 70mm, 2.75, m261, m151, m229, m282, m278, m255a1, flechette, m264, smoke, illumination, apkws, ripple, single, pod]
seats: [PLT, CPLT]
---

## Description

The MH-60M DAP fires 70 mm Hydra rockets from 19-tube M261 pods on its two pylons. The pods are fixed: you aim with the aircraft. A pod holds one rocket type.

The rocket weapon is named `M261`{: .mpd}, after the pod. All the unguided rockets fire from it.

| Rocket | Code on the Weapons Page | What It Does |
| --- | --- | --- |
| M151 | `6PD`{: .mpd} | 10 lb high explosive. General purpose, for personnel and light vehicles. |
| M229 | `6RC`{: .mpd} | 17 lb high explosive. A larger blast than the M151 on a heavier rocket. |
| M282 | `6MP`{: .mpd} | High explosive incendiary, multi-purpose penetrator. For light armour, bunkers and buildings. |
| M278 | `6IR`{: .mpd} | Infrared illumination. Releases a flare after about five seconds of flight. The flare is visible only through night vision. |
| M255A1 | `6FL`{: .mpd} | Flechette. Bursts short of the target and throws 1,179 steel darts forward. For personnel in the open. |
| M264 | `6SK`{: .mpd} | Smoke. Bursts short of the target and drops canisters that lay a white smoke screen. |

The pods are chosen in the pylon loadout. See [Pylon Loadouts]({{ '/weapons/arming/' | relative_url }}#loadouts).

## Launchers and Zones

> Rocket zoning, where a pod is loaded with mixed rocket types by zone and you fire by zone, is not implemented yet in 0.8.0. Each pod carries 19 rockets of one type.
{: .note}

With a different rocket type on each pylon, both pods belong to the one `M261`{: .mpd} weapon.

## Fire Modes

| Mode | Shown As | Behaviour |
| --- | --- | --- |
| Single | `M261/Single`{: .mpd} | One rocket for each press. |
| Ripple | `M261/Ripple`{: .mpd} | Rockets keep firing while the fire key is held. |

Change the mode with the base game's fire mode key.

## Flechette and Smoke Burst {#fuzed}

The M255A1 and the M264 burst in the air before they reach the target. You do not set a range. The rocket sets itself for the point where its line of fire meets the ground. Aim the aircraft at the target and fire.

| | M255A1 Flechette | M264 Smoke |
| --- | --- | --- |
| Bursts short of the ground point by | 400 m | 100 m |
| Shortest range it can be set to | 800 m | 500 m |
| Longest range it can be set to | 7.5 km | 7.5 km |
| Effect | 1,179 darts in a narrow cone. A puff of red smoke marks the burst. | Canisters that smoke for about two minutes. |

> A target closer than the shortest range is not hit as intended. The rocket still bursts at the distance for its shortest range.
{: .warning}

## Engagement Sequence

1. **Weapon**: select `M261`{: .mpd} with **Next Weapon** or the base game's next weapon key. Set Single or Ripple.
2. **Armed**: set Master Arm to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}#master-arm).
3. **Aim**: point the aircraft at the target. With rockets selected, the helmet display shows a cross at the point the rockets will hit.
4. **Fire**: press the fire key, or the **Fire Selected Weapon** keybind.
{: .steps}

The **Fire Rockets** keybind fires one Hydra rocket without selecting the pod. It leaves your selected weapon and fire mode as they were.

## APKWS {#apkws}

The APKWS is a laser-guided 70 mm rocket with a high explosive warhead. It is a separate weapon, named `APKWS`{: .mpd}, with its own 19-rocket pod. On the weapons page its pylon picture shows the code `6PD`{: .mpd}.

The rocket looks for a laser spot after launch, out to 5 km. It follows the aircraft's designator code, the channel set as `LRFD CHAN`{: .mpd} on the laser page.

1. Deploy the FLIR and put it on the target. See [FLIR]({{ '/targeting/flir/' | relative_url }}).
2. Set Master Arm to arm.
3. Switch the laser on with **Fire Laser [TOGGLE]**, or hold **Fire Laser [HOLD]**. See [Laser]({{ '/targeting/laser/' | relative_url }}).
4. Point the aircraft towards the target.
5. Select `APKWS`{: .mpd} and fire, or press **Fire APKWS**.
6. Keep the laser on the target until the rocket hits.
{: .steps}

Another unit can designate instead. Set `LRFD CHAN`{: .mpd} to that unit's code and leave your own laser off.

## Displays

| Where | What It Shows |
| --- | --- |
| Weapons page | Each pod shows its type code and the rockets left. A red triangle marks the selected weapon. |
| Helmet display | The weapon name and rounds on the left side, and the impact cross. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}). |
| FMS weapons systems page | The pod and its rockets in the pylon list |

## Jettison

**Jettison All Stores** drops the rocket pods with the rockets in them. See [Jettison]({{ '/weapons/arming/' | relative_url }}#jettison).
