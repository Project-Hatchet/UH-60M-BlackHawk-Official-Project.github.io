---
title: CCFS
lead: The Crew Counter Fatigue System is a table tennis game for the pilots, played on the inboard MFDs.
keywords: [ccfs, crew counter fatigue system, game, pong, table tennis, host game, join game]
seats: [PLT, CPLT]
---

The Crew Counter Fatigue System (CCFS) is a table tennis game on the MFD. You can play against another H-60 pilot or copilot, or against the computer. It is not a system of the real aircraft.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-crew-counter-fatigue-system-ef640e5691.png' | relative_url }}" alt="CCFS game on the MFD with two paddles and the score line at the top">

## Opening the Page

1. Open the EICAS page on MFD 2 (copilot) or MFD 3 (pilot).
2. Press `T4`{: .vab} (`CCFS`{: .mpd}).
{: .steps}

The CCFS works only on the two inboard screens. The outboard screens (MFD 1 and MFD 4) have no `CCFS`{: .mpd} key.

> While the CCFS is open, waypoints are not drawn on your map pages.
{: .warning}

## Menu

| Key | Label | Function |
| --- | --- | --- |
| `L2`{: .vab} | `Host game`{: .mpd} | Opens a game and waits for another player to join |
| `L3`{: .vab} | Up arrow | Selects the previous player in the list |
| `L4`{: .vab} | Down arrow | Selects the next player in the list |
| `L5`{: .vab} | `Join game`{: .mpd} | Joins the game of the selected player |
| `B4`{: .vab} | `IVHMS`{: .mpd} | Opens the [IVHMS Page]({{ '/displays/mfd/ivhms/' | relative_url }}) |

The list holds yourself and every H-60 pilot or copilot who hosts a game.

- To play against the computer, press `Join game`{: .mpd} while you are selected yourself. You are selected when you open the menu.
- To play against another player, one player presses `Host game`{: .mpd}. The other player selects the host with the arrow keys and presses `Join game`{: .mpd}.

## Playing

| Control | Function |
| --- | --- |
| **Slew Cursor Up** and **Slew Cursor Down** keybinds | Move your paddle |
| `T6`{: .vab} (`PAUSE/PLAY`{: .mpd}) | Starts, pauses and continues the game |
| `T1`{: .vab} (`EXIT`{: .mpd}) | Leaves the game and returns to the menu |

The two keybinds are in the game's own controls menu, under **Controls > H-60 Multi-Function Display**. They are the same keybinds that move the [TAC map cursor]({{ '/displays/mfd/tac/' | relative_url }}#cursor). They have no default key.

A game starts paused. Press `PAUSE/PLAY`{: .mpd} to begin. The line at the top shows the names, the score and the state of the game. The first player to reach 10 points wins.

To leave the CCFS, press `EXIT`{: .mpd} and then any page key on the bottom row.
