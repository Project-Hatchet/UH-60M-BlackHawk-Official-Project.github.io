---
title: TAC Map
---

## Tactical Map <a href="#id-97isbtpjj9fc" id="id-97isbtpjj9fc"></a>

![Figure 1 : Default TAC Map showing the topographical image]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-47ed13c3ed.png' | relative_url }})

The ***ZOOM*** bezel keys change the zoom level of the TAC map ranging from *1x* to *30x*.

![Figure 2 : TAC Action Menu]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-461c123e21.png' | relative_url }})

An action menu can be brought up on the MFD as shown in Figure 2 using the *MFD Slew Action* key found under UH-60M blackhawk under Configure Addons under Controls. The options are,

1. CREATE WAYPT : Creates a waypoint at the current cursor location.
2. SLEW FLIR : Slews the FLIR to the current location.
3. ZOOM IN : Zooms the map in at the cursor location.
4. ZOOMS OUT : Zooms the map out at the cursor location.
5. CTR MODE : Changes the centre mode of the *DYNAMIC* map movement. In the current release build it will not work.
6. EXIT : Exits the action menu.

Controlling the TAC map as co-pilot can be laggy sometimes, especially with high ping to the pilot.

### Map Modes <a href="#lfetq86x0jt4" id="lfetq86x0jt4"></a>

The TAC Map page displays a high resolution moving topographical, satellite or custom map on the MFD. The type of map can be changed via the ***CHART*** bezel key. The options are as shown in Figure 3.

![Figure 3 : Different Chart \[Map\] Options]({{ '/images/uh60m/extra-41bc0ce605.png' | relative_url }})

The default topographical map is defined within the Hatchet H-60 mod for a few frequently used maps, for example CUP Core, Virohlati, base game maps and so on as shown in Figure 1 and Figure 3. This is set using the ***TOPO*** bezel key. The list of topo maps natively supported by Hatchet is present [here]({{ '/guides/map-list/' | relative_url }}).

![Figure 4 : Satellite map for Tanoa]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-266aa58424.png' | relative_url }})

The satellite map set using the ***SAT*** bezel key is taken from the map which the player is on. The satellite map is defined by map maker within the map’s config file as shown in Figure 4 for Tanoa.

The custom map set using the ***CUST*** bezel key is to be included within the mission folder as *tac.paa* . The tac.paa can be anything as per the mission maker as shown in Figure 5. To create your own topographical map for the mission run the following code under the Diagnostics branch,

```
diag_exportTerrainSVG ["path\name.svg", true, true, false, false, false, true];
```

To run Arma 3 in the Diagnostics branch, convert to Development build and run *arma3diag\_x64.exe* instead of *arma3\_x64.exe* . The exe is present at *\<Path\_to\_Steam>/Steam/steamapps/common/Arma 3/arma3diag\_x64.exe* .

If the custom map is not defined in the mission folder a blank screen will be displayed on the **TAC MFD** page. The waypoints and CTAB BFT markers will appear over a blank screen.

![Figure 5 : Custom Map implementation]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-ae919c8a09.png' | relative_url }})

The TAC Map can also be turned off using the ***OFF*** bezel key under the ***CHART*** bezel key. This will display a blank screen on the **TAC MFD** page. The waypoints and CTAB BFT markers will appear over a blank screen.

***RETURN*** bezel key returns to the original bezel key configuration as shown in Figure 1 while retaining the selected map mode.

### CTAB and JVMF Integration <a href="#knrzdm2b5vcl" id="knrzdm2b5vcl"></a>

![Figure 6 : CTAB BFT and TAC Map]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-de1d799ec9.png' | relative_url }})

The TAC Map is linked to the Blue Force Tracker (BFT) from the CTAB mod as shown in Figure 6. The markers and units with a CTAB will appear on the TAC Map. The cursor can be hooked to a particular unit to display the 10 digit grid reference in MGRS coordinates, name of the unit, heading and distance from the helicopter and vehicle type. Figure 7 shows information for an infantry unit and Figure 8 shows information regarding an Anti-Air vehicle.

![Figure 7 : Infantry Unit information]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-2c825068e0.png' | relative_url }})

![Figure 8 : Anti-Air Unit Information]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-4aefd57bc6.png' | relative_url }})

The POSREP marker is shown from the currently selected JVMF message. Waypoints created from JVMF and MicroDAGR will appear on the TAC map.

### Map Control Modes <a href="#id-1xg75tb1g4js" id="id-1xg75tb1g4js"></a>

The centering of the map on the helicopter can be changed using the ***MAP CTR*** bezel key,

1. CTR : The helicopter’s position in the centre of the screen, giving a 360 degree view around the helicopter.
2. DCTR : The helicopter’s position is in the bottom 3/4ths of the screen showing more of what is ahead of the helicopter.

To keep the map moving with the helicopter, set the ***MAP*** bezel key to ***DYNAMIC***. ***DYNAMIC*** will always centre the map to the helicopter’s position depending upon the *MAP CTR* bezel key value.

***STATIC*** keeps the map fixed to the helicopter’s centred position when switching from ***DYNAMIC*** to ***STATIC***.

When controlling the cursor using the *MFD Slew* keys found under *UH-60M* under *Configure Addons* under *Controls*, the map will automatically switch into ***STATIC*** mode and will follow the cursor around when it hits the borders of the MFD.

The cursor will hook itself to the closest waypoint or unit when hovering near it as shown in Figures 7, 8 and 9.

### Waypoints <a href="#h6z9zuv9q3l4" id="h6z9zuv9q3l4"></a>

![Figure 9 : TAC and Waypoint]({{ '/images/uh60m/guides-multi-functional-displays-tac-map-2bb647ca9f.png' | relative_url }})

4-5 waypoints are displayed on the TAC map according to the zoom level. The cursor can be hooked to any waypoint displaying the 10 digit grid reference in MGRS coordinates, name of the waypoint, heading and distance to the waypoint and what type of waypoint it is as shown in Figure 9.

