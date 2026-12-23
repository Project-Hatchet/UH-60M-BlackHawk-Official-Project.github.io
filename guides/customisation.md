---
title: Customisation
---

## Customisation <a href="#lpnd3yko6j5b" id="lpnd3yko6j5b"></a>

All ACE interactions are highlighted in purple. Cockpit doors, fuel probe and hoist require a tool-kit in the player’s inventory to either remove or attach the objects to the blackhawk.

In Zeus or Editor the cockpit doors, fuel probe and hoist can be found in the *Empty* category and are named the following :

1. Blackhawk Fuel Probe
2. Blackhawk Hoist
3. Blackhawk Cockpit Doors

### Door Numbers <a href="#rtv66izcvorv" id="rtv66izcvorv"></a>

![Figure 2 : Location of the interaction for changing Door Numbers]({{ '/images/uh60m/guides-customisation-055e22647d.png' | relative_url }})

The door number can be changed via ACE. The interactions for each window are present in the rearmost window of the cabin door.

The numbers for each tape range from 0 to 9.

### Cockpit Doors <a href="#id-43zzxk8qnxnx" id="id-43zzxk8qnxnx"></a>

![Figure 3 : Cockpit Door ACE Interactions]({{ '/images/uh60m/guides-customisation-7f19a6fde9.png' | relative_url }})

The cockpit doors of the helicopter can be removed and reattached back via ACE interaction. Even if the helicopter spawns without the cockpit doors, a pair can be attached by stealing from another helicopter or by spawning them as assets. They can also be closed or opened from the outside of the helicopter.

### Fuel Probe <a href="#yc8hfauy74z1" id="yc8hfauy74z1"></a>

![Figure 4 : Fuel Probe ACE Interaction]({{ '/images/uh60m/guides-customisation-9c0cb11eb2.png' | relative_url }})

Similar to the cockpit doors, the fuel probe can be attached and detached from the helicopter. They can also be switched between helicopters.

### Extended Range Fuel System <a href="#asj78xotcqtp" id="asj78xotcqtp"></a>

The Extended Range Fuel System (ERFS) can only be attached to the helicopter via the virtual garage. If attached it increases the fuel capacity of the helicopter by providing an internal auxiliary tank. The fuel system is explained in the EICAS Fuel Readings section [here]({{ '/guides/multi-functional-displays/engine-instrument-caution-advisory-system/#_joqos1vjufyk' | relative_url }}).

### Engine Cowl Markings <a href="#pzadjtx56y6r" id="pzadjtx56y6r"></a>

![Figure 5 : Engine Cowl Markings]({{ '/images/uh60m/guides-customisation-7082f61267.png' | relative_url }})

The engine cowl markings can be changed using ACE interaction. The interaction is present near the engine cowls just below the swashplate assembly of the main rotor.

The following options are available,

1. None : No engine markings
2. 7645
3. Grim Reaper
4. Gun Slinger
5. Heavy MEtal
6. Iron Maiden
7. Razor’s Edge
8. Rude Dude
9. Thrasher
10. Thunderstruck
11. Venom
12. Student Driver : This marking will automatically appear when using the Automatic Engine Start option in the scroll wheel menu.

### Hoist <a href="#urivms6qaukn" id="urivms6qaukn"></a>

![Figure 7 : Hoist ACE interaction]({{ '/images/uh60m/guides-customisation-6578dc2e7f.png' | relative_url }})

The Hoist can be detached and reattached via ACE interaction present on the hoist.

### Open/Close Cabin Door <a href="#plv8cy9k92o1" id="plv8cy9k92o1"></a>

![Figure 7 : Opening and Closing cabin door ACE interaction]({{ '/images/uh60m/guides-customisation-83a98d872c.png' | relative_url }})

The cabin doors can be closed and opened from the outside via ACE interaction.

## CBA Settings <a href="#id-8afvtvlknn4j" id="id-8afvtvlknn4j"></a>

### Hatchet Framework <a href="#id-48s0h1kz3zmu" id="id-48s0h1kz3zmu"></a>

![Figure 8 : Hatchet Vehicle Framework CBA Settings]({{ '/images/uh60m/guides-customisation-40f8132787.png' | relative_url }})

Label Update Rates : Frequency of updating the 3D labels on the screen.

1. Enable pointing system : The red finger pointer to denote which interactable object was manipulated.
2. Automatically close action menu : This will automatically close the scroll wheel action menu when using the scroll wheel on any interactable object in the helicopter.

### UH-60M <a href="#id-7730wki4r4bz" id="id-7730wki4r4bz"></a>

#### Common Settings <a href="#jwm3tyjc2jm5" id="jwm3tyjc2jm5"></a>

![Figure 9 : Common Settings for the UH-60M]({{ '/images/uh60m/guides-customisation-a0f73269e4.png' | relative_url }})

Simple Startup : This skips the detailed startup sequence for the helicopter and uses the base game startup option from the scroll wheel.

1. AFM Simple Collective : This is only applicable when flying the helicopter in Advanced Flight Model (AFM). This provides a 1000 feet per minute ascent rate or descent rate when using the keyboard as a collective.
2. Detached Interaction Cursor : Provides a movable cursor for TrackIR or VR users so that they can interact with the interactable switches, knobs and buttons. This does not detach the cursor from control of the helicopter.
3. Detached Cursor Sensitivity : Sets the sensitivity of the detached cursor for TrackIR or VR users.

#### Debug <a href="#id-74ae23o6fkev" id="id-74ae23o6fkev"></a>

![Figure 10 : Debug Messages Settings]({{ '/images/uh60m/guides-customisation-45c04df42b.png' | relative_url }})

Show Engine Over Torque Hints : Displays hints if the engine is over torquing the power shaft. For the first 10 seconds it will show a warning that the main rotor will start to lose RPM in 10 seconds with a countdown. After the initial 10 seconds, the hint will change to state there is now main rotor RPM loss.

1. Enable Debug Message : System chat messages for various functions in the helicopter such as the FD panel.

#### Flight Model <a href="#gwdnd09jmh9s" id="gwdnd09jmh9s"></a>

![Figure 11 : Flight model selection]({{ '/images/uh60m/guides-customisation-ea62b68359.png' | relative_url }})

There are three options for stabilator simulation :

1. Always Enabled : Enables stabilator effect with both mouse and keyboard, and joystick inputs.
2. Joystick Only : Enables stabilator effect with only joystick input. Mouse and keyboard input will be ignored
3. Always Disabled : Disables stabilator effect for both joystick, and mouse and keyboard.

#### FLIR <a href="#g25xb5ivm4ha" id="g25xb5ivm4ha"></a>

![Figure 12 : FLIR CBA Settings]({{ '/images/uh60m/guides-customisation-1947ae2621.png' | relative_url }})

The FLIR Slew Speed settings only apply when using the FLIR camera in PiP mode.

1. FLIR Aim Slew Block Mouse : Detaches the cursor from control of the aircraft when slewing the FLIR camera using the mouse. Not needed if the Aim Slew key is the same as the ACE interaction key.
2. Sync Delay : Delay in seconds between each sync of pilot camera state between the pilot and co-pilot.
3. FLIR Aim Slew Speed : The speed at which the camera moves vertically and horizontally when using the mouse to slew the camera.
4. FLIR Aim Slew Pan Speed : The speed at which the camera moves diagonally when using the mouse to slew the camera.
5. FLIR Key Slew Speed : The speed at which the camera moves vertically and horizontally when using the FLIR Slew Keybinds.
6. FLIR Key Slew Pan Speed : The speed at which the camera moves diagonally when using the FLIR Slew Keybinds.
7. Animate Turret : Animates the turret movement. Disabling it gives a slight performance improvement.

#### HMD <a href="#uha2ojitblhg" id="uha2ojitblhg"></a>

![Figure 13 : HMD Settings]({{ '/images/uh60m/guides-customisation-85ad483fb7.png' | relative_url }})

HMD Default Mode : Specifies whether the HMD by default will be off or on when starting the helicopter.

1. Colour : Controls the colour of the HMD using the three primary colours, Red, Green and Blue. The resultant colour is shown below the setting text. In Figure 13, the resultant colour is Yellow.

   The values range from 0 to 1, corresponding to 0 to 255 on a 8 bit colour range.
2. Brightness : Controls the default brightness of the HMD when switched on.

#### Vehicle In Vehicle (ViV) Settings <a href="#uyxy0jxtoxwh" id="uyxy0jxtoxwh"></a>

![Figure 14 : Vehicle In Vehicle(ViV) Loading Settings]({{ '/images/uh60m/guides-customisation-9b58fcda8a.png' | relative_url }})

1. Maximum Loading Distance : Maximum distance from helicopter to load cargo into ViV space.
2. Loading Time Factor : Multiplier for loading the cargo into ViV space. The default is\
   *2 + mass/100s*.

