---
title: TAC Map
lead: The tactical map page, with its charts, zoom, cursor, hook, action menu, route symbols and caution window.
keywords: [tac, tactical map, moving map, cursor, hook, action menu, waypoint, chart, topo, sat, bft, ctab, cas window]
seats: [PLT, CPLT]
---

The TAC page is a moving map. It shows your aircraft, your route and, with cTab loaded, friendly forces. Press `B5`{: .vab} (`TAC`{: .mpd}) on any MFD to open it.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-tac-map-47ed13c3ed.png' | relative_url }}" alt="TAC map page with the aircraft symbol, the route and the bezel key labels">

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `T4`{: .vab} | `MAP CTR`{: .mpd} | Changes where the aircraft sits on the map: in the centre, or low on the screen so you see more ahead |
| `L4`{: .vab} | Zoom in arrow | Zooms the map in one step |
| `L5`{: .vab} | Zoom out arrow | Zooms the map out one step |
| `R1`{: .vab} | `CHART>`{: .mpd} | Opens the [chart menu](#charts) |
| `R5`{: .vab} | `MAP`{: .mpd} | Changes between `DYNAMIC`{: .mpd} (the map moves with the aircraft) and `STATIC`{: .mpd} (the map stays still) |
| `R3`{: .vab} | `CNCL`{: .mpd} | With the caution window open: closes the window |
| `B4`{: .vab} | `FLIR`{: .mpd} | Opens the [FLIR Page]({{ '/displays/mfd/flir/' | relative_url }}) |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | The [page keys]({{ '/displays/mfd/' | relative_url }}#page-keys) |

There are 30 zoom steps. The zoom is the same for the whole crew.

`SYM`{: .mpd}, `HAT`{: .mpd}, `TIV`{: .mpd}, `ORIENT`{: .mpd}, `SCALE`{: .mpd}, `THRT`{: .mpd}, `OVERLAY>`{: .mpd}, `CONFIG>`{: .mpd}, `POSN>`{: .mpd} and `LEGEND`{: .mpd} are not simulated.

## Charts

Press `R1`{: .vab} (`CHART>`{: .mpd}) to open the chart menu, then pick a chart.

<img src="{{ '/images/uh60m/extra-41bc0ce605.png' | relative_url }}" alt="Chart menu with the TOPO, SAT, CUST, OFF and RETURN keys">

| Key | Label | Chart |
| --- | --- | --- |
| `R2`{: .vab} | `TOPO>`{: .mpd} | Topographic map. Only on supported terrains, see [Supported Terrains]({{ '/mission/editor/#supported-terrains' | relative_url }}). On other terrains it is blank. |
| `R3`{: .vab} | `SAT>`{: .mpd} | Satellite picture of the terrain |
| `R4`{: .vab} | `CUST`{: .mpd} | A picture from the mission maker |
| `R5`{: .vab} | `OFF>`{: .mpd} | Black background |
| `R6`{: .vab} | `RETURN>`{: .mpd} | Closes the chart menu |

The map starts on the topographic chart. Each MFD has its own chart.

The custom chart is a picture named `tac.paa` in the root of the mission folder. It must cover the whole terrain, the same way the satellite picture does. Without the file, the custom chart is black. See [For Mission Makers]({{ '/mission/editor/' | relative_url }}).

## Cursor {#cursor}

Move the cursor with the **Slew Cursor Up**, **Slew Cursor Down**, **Slew Cursor Left** and **Slew Cursor Right** keybinds.

- Moving the cursor sets the map to `STATIC`{: .mpd}.
- Push the cursor against the edge of the screen to scroll the map.
- Press `R5`{: .vab} (`MAP`{: .mpd}) to go back to `DYNAMIC`{: .mpd}. The map follows the aircraft again.
- The rest of the crew sees your cursor, your map position and your hook on their TAC page.

### Hook

Hold the cursor on a symbol while the map is `STATIC`{: .mpd}. After about a second a box shows what it is. This works for waypoints and for friendly units.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-tac-map-2bb647ca9f.png' | relative_url }}" alt="Hook box on a waypoint with its grid, name, heading and distance">

<img src="{{ '/images/uh60m/guides-multi-functional-displays-tac-map-de1d799ec9.png' | relative_url }}" alt="Hook box on a friendly unit from the blue force tracker">

The box shows:

- the grid,
- the name,
- the heading and the distance in nautical miles from your aircraft,
- the type, for example `WAYPOINT`{: .mpd}, `DISMOUNT`{: .mpd} or the name of the vehicle.

## Action Menu

Press the **Cursor Select** keybind to open the action menu at the cursor.

<img src="{{ '/images/uh60m/guides-multi-functional-displays-tac-map-461c123e21.png' | relative_url }}" alt="Action menu at the map cursor">

| Keybind | In the Menu |
| --- | --- |
| **Slew Cursor Up**, **Slew Cursor Down** | Moves the selection |
| **Slew Cursor Left**, **Slew Cursor Right** | Jumps to `EXIT`{: .mpd} |
| **Cursor Select** | Does the selected item |

| Item | Function |
| --- | --- |
| `CREATE WAYPT`{: .mpd} | Makes a waypoint at the cursor |
| `SLEW FLIR`{: .mpd} | Locks the FLIR camera on the point under the cursor. See [FLIR]({{ '/targeting/flir/' | relative_url }}). |
| `ZOOM IN`{: .mpd} | Zooms the map in one step |
| `ZOOM OUT`{: .mpd} | Zooms the map out one step |
| `CTR MODE`{: .mpd} | Not simulated |
| `EXIT`{: .mpd} | Closes the menu |

### Making a Waypoint

1. Move the cursor to the place.
2. Press **Cursor Select**.
3. Select `CREATE WAYPT`{: .mpd} and press **Cursor Select** again.
{: .steps}

The waypoint is named after you, with a number. It is added to the end of the waypoint list in the [Flight Management System]({{ '/displays/fms/' | relative_url }}) and to your MicroDAGR. See [Points and Routes]({{ '/mission/points/' | relative_url }}).

## Route and Symbols

- The current waypoint is drawn as a star.
- A line joins the current waypoint and the next ones, up to six.
- A custom waypoint set on the game map (<kbd>Shift</kbd> + click) takes the place of the current waypoint. It is named `MAP MARK`{: .mpd}.
- The position of the message selected on the [JVMF]({{ '/displays/mfd/jvmf/' | relative_url }}) page is drawn on the map.
- With cTab loaded, the map shows blue force tracker groups and your own laser spot.

Select the current waypoint on the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}) or in the [Flight Management System]({{ '/displays/fms/' | relative_url }}).

## Caution Window

When a new caution or advisory comes up, a window opens on the TAC page. The same window opens on the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}).

- It lists up to six messages.
- Cautions are yellow and come first. Advisories are white.
- The newest message is at the top of its group.
- Press `R3`{: .vab} (`CNCL`{: .mpd}) to close the window. While it is open, the `CHART>`{: .mpd} and `MAP`{: .mpd} keys are hidden.

See [CAS Window on the ND and TAC Pages]({{ '/displays/mfd/eicas/' | relative_url }}#cas-window) and the [message list]({{ '/displays/mfd/eicas-messages/' | relative_url }}).

## Keybinds

The cursor keybinds are in the game's own controls menu, under **Controls > H-60 Multi-Function Display**. None of them has a default key.

| Keybind | Function |
| --- | --- |
| **Slew Cursor Up** | Moves the cursor up |
| **Slew Cursor Down** | Moves the cursor down |
| **Slew Cursor Left** | Moves the cursor left |
| **Slew Cursor Right** | Moves the cursor right |
| **Cursor Select** | Opens the action menu at the cursor, and does the selected item |
