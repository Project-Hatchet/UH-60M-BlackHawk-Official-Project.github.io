---
title: Installation
lead: "Required and optional mods, the two Steam Workshop items, and how to check that the Hatchet H-60 is loaded."
keywords: [install, installation, workshop, requirements, dependencies, cba, ace, hatchet framework, helisim, acre, launcher, development branch, upgrade, 0.8.0]
---

This page describes release 0.8.0.

## Requirements {#requirements}

The Hatchet H-60 needs four other mods. Load all five on every client and on the server, each at its latest version.

| Mod | What It Does for the H-60 |
|---|---|
| [CBA A3](https://steamcommunity.com/sharedfiles/filedetails/?id=450814997) | Addon settings and the event system |
| [ACE3](https://steamcommunity.com/sharedfiles/filedetails/?id=463939057) | The interaction menu, laser codes, fast roping and carrying parts |
| [Hatchet Framework](https://steamcommunity.com/sharedfiles/filedetails/?id=2941986336) | The clickable cockpit: the cursor, the labels and the switch animations |
| [BradMick's HeliSim](https://steamcommunity.com/sharedfiles/filedetails/?id=3806917476) (HeliSim Core), version 1.6.1 or later | The flight model and the aircraft systems: engines, rotor, fuel, hydraulics, electrics and wheels |
| **Hatchet H-60** | This mod |

> The H-60 flies on HeliSim only. Arma's Advanced and Standard flight models are not used.
{: .note}

### Optional

| Mod | What It Adds |
|---|---|
| ACRE2 | Radio support for the aircraft. The H-60's ACRE2 addon loads by itself when ACRE2 is running, and is skipped when it is not. |
| Arma 3 Creator DLC: Reaction Forces | A small compatibility addon for the MH-60M and the MH-60M DAP. It loads by itself when the DLC is loaded. |

See [Compatibility]({{ '/mission/compatibility/' | relative_url }}) for more on how the H-60 works with other mods.

## Steam Workshop

The mod is distributed on the Steam Workshop as two items.

| Item | Use It When |
|---|---|
| [Stable version]({{ site.links.steam }}) | You want the released version. Most players and units want this one. |
| [Development branch](https://steamcommunity.com/sharedfiles/filedetails/?id=3071155671) | You want to test builds before release. It changes often and can break. |

Load only one of the two at a time.

1. Subscribe to the [Stable version]({{ site.links.steam }}), and accept the required mods when Steam offers them.
2. In the Arma 3 launcher, under **Mods**, tick all five mods.
3. Start the game.
{: .steps}

Questions and bug reports go to the [Project Hatchet Discord]({{ site.links.discord }}).

## Verification

1. Open the Eden editor on any map.
2. Place a **UH-60M Blackhawk** from **BLUFOR > NATO > Hatchet H-60**.
3. Make yourself the pilot and press **Play Scenario**.
4. The top left of the screen shows "Press ... For Help" with your **Help Mode** key (<kbd>Left Ctrl</kbd>+<kbd>H</kbd> by default).
5. Look at a switch on the upper console. A marker and the name of the switch appear on it.
{: .steps}

The aircraft is cold when it is placed: everything off, the rotor stopped, the parking brake set and the tail wheel locked.

| What You See | Cause |
|---|---|
| The aircraft is not in the editor list | A required mod is not loaded. |
| No marker or name appears on the cockpit controls | The Hatchet Framework is not loaded, you are in third-person view, or the labels need a rebuild. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#cockpit). |
| The keys do not move the flight controls | The flight controls are HeliSim's own binds. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#flight-controls). |

Next, set up your controls: [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).

## Upgrading from 0.7.x {#upgrading}

Release 0.8.0 changed a lot under the surface. Read this before your first flight.

- Every identifier moved from `vtx` to `hct`: classnames, functions, settings, keybinds and addon names. Missions made with older versions keep working through hidden aliases.
- Your H-60 addon settings and keybinds reset to their defaults once. Set them again.
- Bind these again: the parking brake, the tail wheel lock, **Help Mode** and the FLIR **Copilot Camera**. All H-60 keybinds are now in the game's own controls menu. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}).
- The editor, Zeus and Addon Options categories are now named **Hatchet H-60**.
- The old flight models are gone. The aircraft flies on HeliSim only.
- Simple Startup is gone. You start the aircraft from the cockpit. See [Start-Up]({{ '/flying/startup/' | relative_url }}).
- The MH-60M DAP MLASS variant is retired. A mission that placed one gets a regular MH-60M DAP.

The player-facing summary is in [What's New in 0.8]({{ '/reference/whats-new/' | relative_url }}), and the full list is in the [Changelog]({{ '/reference/changelog/' | relative_url }}).

## Multiplayer

Every client and the server need the same versions of all five mods.

> Server admins: the PBO set and the file names changed in 0.8.0. Delete the old mod folder and copy the new one whole. Do not copy the new files over the old folder.
{: .warning}

Some settings are the same for every player and are taken from the server. They are marked on the [Addon Settings]({{ '/getting-started/settings/' | relative_url }}) page.
