---
title: Changelog
lead: UH-60M development history and release notes.
---

## V0.6 - 2022-09-29

#### MFD FLIR Page Overhaul

* FLIR synchronization between crew fixed
* FLIR no longer drifts when copilot controls it
* FLIR no longer drifts when slewing while helicopter is moving
* Laser spot tracker implemented (manual mode and 4 bar scan)
* Weapons information subpage added to FLIR
* Hellfire launch settings can be configured from MFD
* Hellfire launch symbology and TOF implemented
* Waypoints can be created and slewed to
* Currently aimed at waypoint is displayed
* Pylons can be reassigned between pilot and copilot through WPN CTRL subpage
* Laser designator channel can be configured
* Laser spot tracker designator channel can be configured
* Hellfire primary and alternate channels can be configured
* FLIR is stowed by default and has 25 second cooldown when starting
* General update of MFD FLIR page UI
* Pylons can be jetissoned to reduce weight and improve performance

#### MFD EICAS Page & Damage system overhaul

* EICAS shows in depth cautions for component damage
* FLIR can get shot out and fail
* RWR can get shot out and fail
* MFDs can get shot out and fail
* Implemented advisories for new JVMF messages and replies
* Implemented an advisory for when the laser is on
* Master caution system functional
* Caution overlay added to ND and TAC pages to alert user of new cautions and advisories

#### MFD TAC Page overhaul

* TAC map redesigned to match real one
* TAC map and cursor are now fully synchronized between players
* Vt7 added to maps
* TAC "hooking" implemented (user can overlay cursor on vehicle or group to see info)
* Forward mode added where own heli is in bottom 3/4ths of screen instead of centered
* Map types can be selected (topo, sattelite, custom)
* Custom maps implemented (just place a file called tac.paa in the mission folder)
* BFT renders more reliably at more zoom levels

#### MFD PFD Page overhaul

* Artificial horizon now has a better center marker
* ARC subpage showing waypoints
* HOVER subpage showing hover info
* Radar altimeter gets hidden above working altitude

#### HUD improvements

* New variant of HUD added for the HH and UH variants
* HUD monocle overlay added when using HUD without NVGs
* HUD no longer disappears for copilot

#### SFMPlus / Overtorque changes

* Overtorque no longer causes damage
* Overtorque now causes a reduction in main rotor RPM - and a loss of lift
* An SFM rotor RPM limiting script has replaced the anti lift script, meaning rotors will now realistically idle
* RPM limiter is once again functional in AFM
* Sling loading cargo is now counted in to the torque calculation

#### Rotor brake implemented

* Rotor brake is now functional
* Rated for use up to idle
* Rotor brake interlock will stop users from setting PCLs to FLY with rotor brake on
* When engaging brake with over NR of over 60, damage to the main rotor system will occur
* Doing a full rotor brake stop with rotors at full RPM will result in a complete destruction of the rotors

#### Flight Director expansion

* FMS Coupled mode implemented. When FMS is coupled the aircraft will follow the heading to the current waypoint
* Auto hover implemented
* Standby keybind fixed - now works in SFM and disables all FD modes

#### Interactive customizaiton

* Door number tape can now be adjusted with ACE Interactions
* Engine cover markings can be changed with ACE Interactions
* Doors, probe and hoist can be attached and removed in game by players with a toolkit in their inventory
  * In zeus or editor, the following items can be found in the "Empty" category: "Blackhawk Fuel Probe", "Blackhawk Hoist", "Blackhawk Cockpit Doors"

#### Art, model & variant updates

* Major texture & material overhaul
* Model update for the MH-60M, added variant-specific ASE and antennas
* MH-60M MLASS(4 pylon) variant added
* New model and texture added for AGM-114
* New model and texture added for M261 Rocket Pod
* Model update for HH-60G/M, exterior more accurately resembles a -G model now
* New texture for HH-60G/M
* Firefighting skin added for HH-60G/M
* Rotor transparency fixed, should result in less graphical glitches
* Cockpit doors are animated
* Cockpit window glass material updated
* Pilots are no longer invisible from cargo LOD
* Cockpit light now also paired with cabin light (will be split out in to separate switches in the future)
* Cold start panel functional with battery and APU indicatorss
* M-230 Sound overhauled to be on par with Apache mod

#### Misc bugfixes & improvements

* Flare launch mempoints updated to fire flares forward
* Geo physx lod updated to stop satan dragging the 60 back down to hell
* Wheel brakes fixed
* AI can now fire doorguns
* Heavier helicopters are no longer more agile
* Removed sensor panel from copilot seat
* Added automatic startup feature (usable from action menu)
* Removed "altis\_flooded" pbo

#### Known issues:

* Controlling TAC as copilot can be laggy at times, especially with high ping to the pilot

## V0.5.2 - 2022-04-22

### Added

1. HMD to show both Q1 and Q2 in SFM+ and AFM.
2. CCFS moved to EICAS.
3. FLIR moved to TAC.
4. IVMHS is a bottom row bezel key.

### Fixed

* SFM+ stab profiles tweaked
* Debug messages now off by default.
* EICAS labels now show NP1 and NP2 correctly.
* HMD Q value synced to EICAS value.
* PCL IDLE indent no longer missing in SFM+.
* SFM+ Torque tweaked.
* Handoff to co-pilot fixed.
* Markings fixed for multiplayer.

## 0.5.1 - 2022-04-01

### Added

1. **CCFS (Counter Crew Fatigue System / Pong) ->** This is a fully functional pong game integrated in to the MFDs. The CCFS can only be used on the inboard MFDs (number 2 and 3). The CCFS can be accessed from the PFD page, using the bezel key in the top right. The controls are your TAC map slew up and down controls. It can both be played against other human players, and against a rudimentary AI.
2. **IVHMS ->** Integrated Vehicle Health Management System. This is a page with debug information inspired by the real blackhawk. It can be accessed through the action menu(if cockpit interaction breaks), or the PFD page through a top bezel key. It will show on all MFDs at the same time, as it overrides a lot of rendering code. This does not add any in-game relevant capability to the blackhawk, but is used for bug reports.
3. **Full function SFM Autopilot ->**The flight director now works on standard flight model. On SFM it also gains the additional features of the IAS and HDG hold modes. AFM functionality remains unchanged.
4. **Navigation Display ->** An MFD page meant for navigating. It displays RWR, waypoints, and hover symbology. Display mode can be cycled through one of the top bezel keys. The right bezel keys allow waypoint cycling.
5. **ESIS Boot sequence ->** The ESIS on startup will now play a little boot sequence - no functionality changed
6. **Engine Cover Art ->** Through the eden editor object properties, engine art can be selected, inspired by the 160th SOARs engine art in Mogadishu
7. **MP Compatibility for waypoint cycling ->** There was previously a bug where if someone who isn't the group lead changes the selected waypoint, it'll reset after a couple seconds, this should be fixed now
8. **SFM+ ->** The same engine simulation system as on the apache mod. Adds realistic engine readouts and torque limits to the helicopter. SFM+ takes helicopter weight in to account, meaning a fully loaded DAP will need a lot more handling care than an empty slick.
9. **TAC Overhaul ->** Improved maps for the map display Improved iconography for blue force tracker CTAB BFT integration - when using CTAB, your TAC map will show the same units visible on CTAB (other markers are not synced)
10. **CTAB - JVMF Integration ->** Any marker placed in CTAB(only tested on TF\_Ghost\_1\_4\_1 upload) will be sent to the JVMF system as a POSREP message, and as such waypoints can be created from it.

### Fixed

* Rotor collision bug fixed
* General Improvements to the MFD UIs
* Improvement to materials used.
* EICAS Page overhauled
* AFM Land-Contacts reduced to improve performance.

## 0.1.0 - 2019-06-01

### Added

* Interaction configuration
* Basic startup process
* Pilot & Copilot cockpit interaction
* Fixed page MFDs
* PFD page
* ESIS display
* Clock display

