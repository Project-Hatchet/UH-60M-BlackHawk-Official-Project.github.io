---
title: Door Guns
lead: "The M134 door miniguns: which aircraft have them, making the gun ready, firing arcs, and the fixed forward miniguns of the MH-60M DAP."
keywords: [door guns, m134, minigun, door gunner, safety cover, power switch, safe, ammo can, firing arcs, turn out, dap, fixed forward, 2x m134, m134 lo]
seats: [CREW, PLT]
---

## Description

The door gun is the M134 minigun, one at each gunner's window. The left and right door gunners fire them. On the MH-60M DAP the same two guns are fixed to point forward and the pilot fires them.

| Aircraft | Guns | Fired By |
| --- | --- | --- |
| UH-60M Blackhawk | 2 M134 door miniguns | Left Door Gunner, Right Door Gunner |
| UH-60M Slick | 2 M134 door miniguns | Left Door Gunner, Right Door Gunner |
| MH-60M | 2 M134 door miniguns | Left Door Gunner, Right Door Gunner |
| HH-60G/M Pavehawk | 2 M134 door miniguns | Left Door Gunner, Right Door Gunner |
| MH-60M DAP | 2 fixed forward M134 miniguns | Pilot |
| HH-60M MEDEVAC | None. The window seats have no gun. | |
| S-70i | None. The crew chief seats have no gun. | |

| | Door Minigun |
| --- | --- |
| Rounds | 4,400 for each gun |
| Tracer | Every fifth round |
| Rate of Fire | About 4,000 rounds per minute |

> The M134 is the only door gun in 0.8.0. Other door guns, such as the M240, are not implemented.
{: .note}

## Making the Gun Ready {#ready}

The gun starts on SAFE. Use the cockpit interaction on the gun's control box. See [Controls]({{ '/getting-started/controls/' | relative_url }}) for the interaction.

1. Get in the **Left Door Gunner** or **Right Door Gunner** seat.
2. Turn out with the base game's Turn Out action. Turned out is the gun position.
3. Click **Safety cover up**.
4. Click **Power on**.
{: .steps}

To make the gun safe again, click **Power off** or **Safety on**. Closing the safety cover also switches the power off.

While the gun is safe it is loaded with a dummy magazine named `SAFE`{: .mpd} and cannot fire.

Click the ammunition can beside the gun to read the rounds remaining.

> **Help Mode** (controls menu, **H-60 Interface**) shows the labels for the safety cover, the power switch and the ammo count check.
{: .tip}

## Firing

Fire with the base game's fire key. The gun is aimed by hand; it is not stabilised.

- A long burst blurs the gunner's view and shakes the camera. The blur builds during the burst and clears about half a second after you stop.
- Master Arm does not affect the door guns. Each gunner has their own safety.
- The door guns are not shown on the weapons page.

## Firing Arcs {#arcs}

The arcs match the real mount limits.

| | Left Gun | Right Gun |
| --- | --- | --- |
| Up | 1.5 degrees | 1.5 degrees |
| Down | 55 degrees | 55 degrees |
| Forward of straight out | 90 degrees (dead ahead) | 78 degrees |
| Aft of straight out | 81 degrees | 81 degrees |

## The Door Gunner Seats

- A door gunner who is turned out is at the gun. Turned in, the gunner sits inside and the cabin sound is muffled; turned out, you hear the full slipstream.
- On the MH-60M, the **IZLID** keybinds point the IR pointer along your door gun. See [Night Vision]({{ '/targeting/nvs/' | relative_url }}#izlid).
- The right door gunner can become the hoist operator. While they are on the hoist, the right minigun is unmanned. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).
- The **Move To Cockpit** interaction at the gunner seats moves you to the pilot seat if it is empty, otherwise to the copilot seat. It is shown only while one of the two is empty.
- The mission maker can remove the gunner seats with **Hide Gunner Seats** in the vehicle appearance settings. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

All the seats are described in [Crew Stations]({{ '/aircraft/crew/' | relative_url }}).

## MH-60M DAP Fixed Miniguns {#dap-fixed}

On the DAP the two M134 miniguns are fixed and point forward. The pilot fires them, and aims with the aircraft. They share 5,000 rounds.

The weapon is named `2x M134`{: .mpd}. It has two rates of fire. Change between them with the base game's fire mode key.

| Fire Mode | Rate |
| --- | --- |
| `2x M134`{: .mpd} | High |
| `M134 LO`{: .mpd} | Low |

1. Select `2x M134`{: .mpd} with **Next Weapon** or the base game's next weapon key.
2. Set Master Arm to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}#master-arm).
3. Point the aircraft at the target. With a gun selected, the helmet display shows a circle at the point the rounds will hit.
4. Hold the fire key, or the **Fire Selected Weapon** keybind.
{: .steps}

The weapons page shows `GUNS`{: .mpd} with the rounds remaining.

The fixed miniguns are part of the aircraft, not pylon stores. They cannot be jettisoned or given to the copilot.

> A fixed forward mode for the door guns of the other aircraft is not implemented in 0.8.0. Only the DAP's guns point forward.
{: .note}

The DAP's two crew chiefs sit at the back of the cabin and have no gun. They can fire a personal weapon.
