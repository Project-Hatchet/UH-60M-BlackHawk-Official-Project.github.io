---
title: Lighting
lead: "The exterior and interior lights, their switches and their keybinds."
keywords: [lights, lighting, landing light, search light, searchlight, collision lights, anti-collision, position lights, cockpit light, cabin light, panel lights, instrument panel light, console light, formation lights]
seats: [PLT, CPLT]
---

## Description

Either pilot can work every light. The lights belong to the aircraft: a light one pilot switches on is on for everyone, and a crew member who boards later sees what is lit.

| Light | Control | What It Lights |
|---|---|---|
| Landing light | **Landing Light** point, one for each pilot | A white light that tilts forward and back. |
| Search light | **Search Light** point, one for each pilot | A white light that tilts and turns left and right. |
| Collision lights | **Collision lights** switch | Two flashing red lights on the tail. |
| Position lights | **Position lights** switch | A red light on the left and a green light on the right. |
| Cockpit and cabin light | **Cockpit light** switch | A blue-green light in the cockpit and another in the cabin. One switch works both. |
| Panel lighting | **Upper Console Light**, **Lower Console Light** and **Instrument Panel Light** knobs | The lettering and markings of that panel. |

The switches and knobs are on the upper console. See the [Cockpit Tour]({{ '/aircraft/cockpit/' | relative_url }}#lights-and-wipers) for how to work them.

The lights do not need electrical power in 0.8.0. They work with the batteries off.

## Landing Light and Search Light

Each light has one point in the cockpit that does two things.

1. Look at the **Landing Light** or **Search Light** point.
2. Press **Interact** (default <kbd>F</kbd>) to switch the light on or off.
3. Use **Previous Setting** and **Next Setting** (default mouse wheel), or hold **Interact** and move your view, to aim the light.
{: .steps}

| Light | Aim |
|---|---|
| Landing light | Tilts through 90 degrees. |
| Search light | Tilts the same way, and turns up to 90 degrees left and right. |

`LANDING LIGHT ON`{: .mpd} shows on the EICAS while the landing light is on. The search light has no advisory.

Both lights are visible at night only.

### Keybinds

The keybinds are in the game's controls menu under **H-60 Cockpit**. None has a default key. Each press moves the light 5 degrees.

| Keybind | What It Does |
|---|---|
| **Landing Light Up**, **Landing Light Down** | Tilts the landing light forward or rearward. |
| **Search Light Up**, **Search Light Down** | Tilts the search light forward or rearward. |
| **Search Light Left**, **Search Light Right** | Turns the search light. |

There is no keybind that switches a light on or off. Use the point in the cockpit.

## Panel Lighting

The three panel lighting knobs each set the brightness of one panel: the upper console, the lower console and the instrument panel. Each knob has eleven levels, from off to full. Scroll to change it two levels at a time, or drag it for single levels.

## Not Implemented

> The formation lights, the infrared mode of the search light, and separate cabin dome lights are not implemented in 0.8.0. The lights are not connected to the electrical system.
{: .note}

## Cautions and Advisories

| Message | Type | Shown When |
|---|---|---|
| `LANDING LIGHT ON`{: .mpd} | Advisory | The landing light is on. |
