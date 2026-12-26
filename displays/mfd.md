---
title: Using the MFDs
lead: The four Multi Functional Displays in front of the pilot and the copilot, with their bezel keys, how to press them, page selection and what the crew shares.
keywords: [mfd, multi functional display, bezel keys, buttons, pages, pfd, eicas, nd, tac, cursor, brightness, damage]
seats: [PLT, CPLT]
---

## Description

The H-60 has four Multi Functional Displays (MFDs). Each one can show any of the pages listed below. The pilot and the copilot select pages with the bezel keys around their own two screens. Other crew and passengers cannot operate the MFDs.

The screens are numbered from left to right.

| Screen | Position | Operated By | Page at Start |
| --- | --- | --- | --- |
| MFD 1 | Copilot, outboard | Copilot | PFD |
| MFD 2 | Copilot, inboard | Copilot | EICAS |
| MFD 3 | Pilot, inboard | Pilot | EICAS |
| MFD 4 | Pilot, outboard | Pilot | PFD |

## Power and Brightness

The MFDs are always on. They do not need battery or generator power, and they do not go dark when the aircraft is shut down.

> The real aircraft has power and brightness controls for each display. They are not implemented yet in 0.8.0: the screens have one fixed brightness.
{: .note}

## Bezel Keys

Every screen has 24 bezel keys, six on each side. They are named by their side, top (T), right (R), bottom (B) and left (L), and numbered left to right and top to bottom: `T1`{: .vab}–`T6`{: .vab}, `R1`{: .vab}–`R6`{: .vab}, `B1`{: .vab}–`B6`{: .vab}, `L1`{: .vab}–`L6`{: .vab}.

The label of a key is drawn on the screen next to it. The function of a key changes with the page.

Some pages draw labels for keys that do nothing. Each page lists them as not simulated.

## Pressing Keys

The bezel keys are part of the clickable cockpit.

1. Look at the key. Its name shows, for example *EICAS* or *Zoom in*.
2. Press **Interact** (default <kbd>F</kbd>), or bring out the cockpit mouse cursor and click the key.
{: .steps}

A key works when you release it. The `TEST`{: .mpd} key on the EICAS page is the one key that works while you hold it. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}) for the interaction keys and the mouse cursor.

The bezel keys have no keybinds of their own. The MFD has five keybinds, for the map cursor:

| Keybind | Function |
| --- | --- |
| **Slew Cursor Up**, **Down**, **Left**, **Right** | Moves the cursor on the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}#cursor). Up and Down also move your paddle in the [CCFS]({{ '/displays/mfd/ccfs/' | relative_url }}). |
| **Cursor Select** | Opens the action menu at the map cursor |

They are in the game's own controls menu, under **Controls > H-60 Multi-Function Display**. None of them has a default key. See the [Keybind Reference]({{ '/reference/keybinds/' | relative_url }}).

## Page Keys {#page-keys}

Five keys on the bottom row select a page. They work on every page.

| Key | Label | Page |
| --- | --- | --- |
| `B1`{: .vab} | `PFD`{: .mpd} | [Primary Flight Display]({{ '/displays/mfd/pfd/' | relative_url }}) |
| `B2`{: .vab} | `ND`{: .mpd} | [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}) |
| `B3`{: .vab} | `EICAS`{: .mpd} | [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) |
| `B5`{: .vab} | `TAC`{: .mpd} | [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) |
| `B6`{: .vab} | `JVMF`{: .mpd} | [JVMF]({{ '/displays/mfd/jvmf/' | relative_url }}) |

The `B4`{: .vab} key changes with the page that is showing:

| Page Showing | Label | Function |
| --- | --- | --- |
| PFD | `ARC`{: .mpd}, `HOVER`{: .mpd} or `HSI`{: .mpd} | Changes the compass mode |
| EICAS, ND, JVMF, CCFS | `IVHMS`{: .mpd} | Opens the IVHMS page |
| TAC | `FLIR`{: .mpd} | Opens the FLIR page |

## What the Crew Shares

- A page change is sent to the whole crew. Both pilots see the same page on each screen.
- You can press only the keys of your own two screens.
- Aircraft data is the same for everybody: cautions, waypoints, the map zoom and the FLIR picture.
- A few things are your own: the EICAS box paging and test, and the helmet display.

## Cautions on Every Page

The cautions and advisories are listed on the EICAS page. When a new message comes while you look at the ND or the TAC page, a small CAS window opens on that page. See [CAS Window on the ND and TAC Pages]({{ '/displays/mfd/eicas/' | relative_url }}#cas-window).

## Damaged Screens

Each MFD can be damaged on its own.

- A damaged screen flickers to another page for a moment and then returns. It flickers more often as the damage grows.
- A badly damaged screen goes dark and shows cracked glass.

A repair brings the screen back. See [Damage and Failures]({{ '/aircraft/damage/' | relative_url }}).

## Pages

<div class="table-wrap" markdown="1">

| Page | What It Shows | How to Open It |
| --- | --- | --- |
| [Primary Flight Display (PFD)]({{ '/displays/mfd/pfd/' | relative_url }}) | Attitude, airspeed, altitude, heading, torque and rotor speed | `B1`{: .vab} |
| [Navigation Display (ND)]({{ '/displays/mfd/nd/' | relative_url }}) | Compass, route, hover symbols and threat warning symbols | `B2`{: .vab} |
| [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) | Engine and rotor gauges, fuel, cautions and advisories | `B3`{: .vab} |
| [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}) | The complete list of warnings, cautions and advisories | On the EICAS page |
| [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) | Moving map | `B5`{: .vab} |
| [JVMF]({{ '/displays/mfd/jvmf/' | relative_url }}) | Text and position messages | `B6`{: .vab} |
| [FLIR]({{ '/displays/mfd/flir/' | relative_url }}) | Camera picture, laser format and weapons format | `B4`{: .vab} on the TAC page |
| [IVHMS]({{ '/displays/mfd/ivhms/' | relative_url }}) | Version and mod information for bug reports | `B4`{: .vab} on the EICAS, ND, JVMF or CCFS page |
| [CCFS]({{ '/displays/mfd/ccfs/' | relative_url }}) | A table tennis game | `T4`{: .vab} on the EICAS page, MFD 2 and MFD 3 only |

</div>

The pilot and the copilot each also have a [Flight Management System]({{ '/displays/fms/' | relative_url }}) on the centre console and a [helmet display]({{ '/displays/hmd/' | relative_url }}).
