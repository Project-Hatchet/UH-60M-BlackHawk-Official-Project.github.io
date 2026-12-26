---
title: Night Vision
lead: "What the H-60 gives you for flying and fighting at night: night vision goggles with the helmet display, the FLIR as a night aid, the IZLID IR pointer and IR illumination rockets."
keywords: [night vision, nvg, goggles, night flying, hmd, helmet display, flir, thermal, izlid, ir laser, ir pointer, m278, illumination]
seats: [PLT, CPLT, CREW]
---

The H-60 is flown at night with night vision goggles (NVG). The helmet display puts the flight data into the goggles, and on the aircraft that have one the FLIR gives a thermal picture on an MFD.

> FLIR video is shown on the MFDs and in the fullscreen view only. It is not shown in the helmet display.
{: .note}

## Night Vision Goggles

Wear night vision goggles from your inventory and switch them on with the base game's night vision key. The mod adds no goggles of its own. They work in every seat.

## Helmet Display With Goggles

The pilot and the copilot each have a helmet display. Turn it on from the HUD page of the FMS (`MSN SYS`{: .mpd}, then `HUD`{: .mpd}). See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).

- With night vision goggles on, the symbols show in the goggles.
- Without goggles, the symbols show in a small eyepiece in front of one eye.
- The display is hidden while you are in the fullscreen FLIR view.

Set the brightness with `BRT`{: .mpd} and `DIM`{: .mpd} on the same FMS page. The colour and the starting brightness are settings under **Hatchet H-60 > HMD**.

On the MH-60M and the MH-60M DAP the helmet display also shows a triangle where the FLIR is looking, and four ticks around it while the laser designator is on.

## FLIR as a Night Aid

On the MH-60M, the MH-60M DAP and the HH-60G/M Pavehawk, the FLIR can be used to see at night. See [FLIR]({{ '/targeting/flir/' | relative_url }}).

| Vision Mode | Name on Screen | Use at Night |
| --- | --- | --- |
| Night Vision | `NVG`{: .mpd} | An amplified picture, like the goggles |
| Thermal, White Hot | `WHOT`{: .mpd} | Shows temperature differences. People and running vehicles stand out. |
| Thermal, Black Hot | `BHOT`{: .mpd} | The same, with hot objects dark |

- The copilot can keep the FLIR picture on an MFD, or in the fullscreen view, and talk the pilot on to obstacles and the landing zone.
- The camera points where it is slewed or locked. It does not follow your head.
- Thermal shows temperature differences, not light.

## IZLID IR Pointer {#izlid}

The MH-60M and the MH-60M DAP have an IZLID infrared pointer. Use it to point out a target or a landing zone to other units that wear goggles.

| Keybind | Action |
| --- | --- |
| **IZLID** | Toggles the IR pointer |
| **IZLID [HOLD]** | IR pointer on while held, off on release |

The keybinds are under **Controls > H-60 Weapons** and have no default key.

- From the pilot or copilot seat, the beam points straight ahead of the aircraft.
- From a door gunner seat, the beam follows the door gun.

It does not need Master Arm. It is not a designator: it does not guide weapons.

## IR Illumination Rockets

The MH-60M DAP can carry the Hydra 70 M278 rocket. It releases an infrared flare after about five seconds of flight. The flare is visible only through night vision. See [Hydra 70 Rockets]({{ '/weapons/rockets/' | relative_url }}).

## Cockpit and Exterior Lights

The cockpit and exterior lighting is described in [Lighting]({{ '/aircraft/lighting/' | relative_url }}).
