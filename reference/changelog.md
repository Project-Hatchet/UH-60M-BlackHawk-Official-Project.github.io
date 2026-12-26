---
title: Changelog
lead: What changed in each Stable release of the H-60 pack.
keywords: [changelog, release notes, version, update]
---

This page is generated from the mod's own Stable changelog. Numbers such as
`#672` are pull requests in the [mod repository]({{ site.links.github }}).

## 0.8.0


### Requires

- BradMick's HeliSim 1.6.1 or later. The H-60 now flies on HeliSim: the old engine, flight director and flight model addons are gone, and Arma's Advanced and Standard flight models are no longer used #632 #672

### Read first

- Every identifier moved from vtx to hct (Hatchet): classnames (hct_UH60M, hct_MH60M_DAP and so on), functions, CBA settings, keybinds and addon names. Missions made with older versions keep working through hidden aliases. **Your H-60 CBA settings and keybinds reset to defaults once** #668
- Server admins: the PBO set and file names changed. Delete the old mod folder and copy the new one whole #668 #694
- Bind again: the parking brake (HeliSim "Parking Brake - Release/Set"), the tail wheel lock (HeliSim "Tail Wheel - Unlock/Lock"), "Help Mode" (H-60 Interface) and "Copilot Camera" (H-60 FLIR), now in the game's own controls menu #672 #673
- The editor, Zeus and Addon Options categories are now named "Hatchet H-60" #668

### Flight model (HeliSim)

- Engines, rotor, drivetrain, fuel, hydraulics and electrics run on HeliSim, with the full APU, engine start and shutdown sequence in the cockpit #632
- Flies on HeliSim's own rigid body, fitted to UH-60A flight test data at 18,000 lb: pedal position by airspeed, pitch attitude and stick position in cruise, 2.4 degrees left side low in the hover, on the aircraft's power curve #672
- Torque follows gross weight and air density, and the aircraft loses speed with altitude #672
- The flight controls are mixed as the UH-60's mixing unit mixes them: cyclic and tail rotor pitch come in with collective #672 #693
- Pedals: centered pedals hold the nose straight on the ground, the hover takes about a third left pedal, and neutral is at 90 kt #693
- Keyboard and mouse fly through HeliSim's rate command: a key or the mouse asks for a rate, and the aircraft holds its attitude on release. Auto pedal and auto taxi are available for keyboard pilots #672
- SAS, attitude hold, altitude hold, heading hold and turn coordination are HeliSim's, sized to the new aircraft; the attitude hold is a pure attitude hold at every speed #672
- The wheels are HeliSim's: struts, tire grip, braked mains and a castoring tail wheel with a lock. The aircraft taxis on the rotor's push, the pedals turn it on the ground, and the parking brake holds it on a slope #672

### Added

- Hoist operator role: the right crew chief can enter the hoist station by ACE self-interaction and becomes the aircraft's hoist operator, on every variant with the pendant seat #630
- Hydra 70 rocket pods by warhead: M151 high explosive, M229, M282 high explosive incendiary, M278 infrared illumination, M255A1 flechette and M264 smoke, picked in the loadout menu. The rockets are our own, from the AH-64D, with its models, motor smoke and flight behaviour #694
- New weapon sounds from the AH-64D for the M230, the Hellfire, the Hydra and the APKWS #694
- The backup hydraulic pump is modelled: it needs AC power, recharges the APU accumulator after a start, and comes on when a main pump loses pressure #679
- APU accumulator: an APU start needs pressure in it, the Hand Pump APU Accumulator interaction in the cabin refills it with no electrical power, and Check Accumulator Pressure reads it #679 #691
- New cautions and advisories: APU ACCUM LOW, PRIME BST PUMP ON, PRI SERVO 1 FAIL, PRI SERVO 2 FAIL, STAB DEGRADED #679 #680
- Developer Mode setting (Hatchet H-60 > Developer): a live HeliSim state panel, script debug messages and the Automatic Engine Startup, which is not a supported way to start the aircraft #663 #674

### Changes/improvements

- The EICAS cautions and advisories are drawn in the manual's seven boxes, newest first, with paging on the two lower boxes; several messages now read as in the manual #680
- MASTER CAUTION acknowledges only cautions that have been showing for two seconds, and acknowledges for the whole crew #680 #681
- One helmet display for every H-60, the HUD-24T layout. The MH-60M keeps its waypoint, FLIR line-of-sight and weapon aiming symbols on top; its old display, the DVE hover page and the decluttered modes are retired. **A default of "Imperial Decluttered" or "Metric Decluttered" needs setting again** #682
- Door minigun firing arcs match the real mount limits: 1.5 degrees up and 55 down, 81 degrees aft, the left gun to dead ahead and the right gun to 78 degrees forward #633
- The MH-60M DAP MLASS variant is retired. Missions that placed one keep working: the old classname spawns a regular MH-60M DAP #631
- The rocket weapon is named M261, after its pod; M299 is the Hellfire launcher #694
- The FLIR and sling camera picture on the MFDs keeps its proportions on any monitor, including ultrawide #668
- MEDEVAC window seats and S-70i crew chief seats start turned in #630
- Passengers in the "(hoist controls)" seat no longer get hoist control; only the hoist operator does #630
- Every player-facing name, tooltip and hint comes from the stringtables, so the pack can be translated #668
- Removed cautions the aircraft does not have: HULL INTEGRITY CRIT, LEFT STN HANG, RIGHT STN HANG, FLIR FAIL, MFD BUS ERR and EGI FAIL #680

### Fixed

- EICAS cautions and advisories show for every crew member, not only for whoever owns the aircraft #681
- The hoist hook, IR laser and cockpit switch keybinds no longer trigger while you are not in an H-60 #664 #669
- Both pilots can no longer slew the FLIR at the same time: whoever opens the fullscreen FLIR first has control #670
- The FLIR lock no longer grabs a vehicle far off that you were not looking at, and one press no longer locks and releases at once #668
- The copilot's fullscreen FLIR opens in the selected vision mode, and leaving the aircraft in the fullscreen FLIR no longer leaves its camera behind #668
- Diagonal streaks across the MFDs that turned with your view #668
- Ripple fire works with the Fire Selected Weapon key, and the HMD weapon name and fire mode stay correct after a fire keybind #687 #694
- Cabin, kneeling, DAP passenger, S-70i and MH-60S GAU-21 seat firing arcs now apply #633
- Stabilize Hook and the hoist winch keys work for crew who do not own the aircraft #668
- Vehicle-in-vehicle loading no longer unloads the carrier by mistake #668
- FLIR track waypoints created from the FMS no longer complete on their own #668
- A damaged MFD's flicker no longer leaves the screen on the wrong page #668
- Attaching a removed part (rescue hoist, fuel probe, cockpit doors, ERFS tank) works while you are still carrying it #630
- Script errors removed from the game log across the ACRE pages, FLIR, JVMF, hoist and module start-up #668

## 0.7.10


### Fixed

- Door seats lock with the correct cabin door on each side, and walking up to a door no longer makes its seats' interactions disappear #612
- UH-60M Slick door gunner seats are usable again - they were being locked by the cabin door logic #626
- Cabin sound: door gunners and MEDEVAC window seats are muffled when turned in and hear the full slipstream when turned out; bench and door seats are muffled #617
- Flight director and fuel readouts no longer leak between aircraft - each helicopter keeps its own state, which also addresses the spinning/rolling on the ground after a pilot/copilot handoff #597
- FMS fuel page shows each aircraft's own consumption, time and range #597
- Move to Cabin is always available and falls back through door gunner, troop commander and cargo seats; Move to Cockpit goes to the pilot seat first #604
- FLIR: geolock indicator disappears when the lock is dropped #606
- FLIR: no camera drift at rest - slew deadzone corrected, with a new setting to tune it #594
- MFD Create Waypoint works on the first press #615
- Waypoint 1 draws its marker on the TAC map, including a lone first waypoint #625
- ACRE radio on/off and channel changes now show on both pilots' FMS immediately; frequency readout fits its outline #595 #601
- ERFS tanks carried with ACE no longer collide with the aircraft #623
- MH-60M cockpit doors no longer appear on spawn #599
- S-70i instrument corrections #624
- EICAS no longer floods the game log #614

### Added

- MFOS (Martin Baker) crew chief seats at the gun stations on every variant #626
- MH-60M DAP aft crew station: two crew chief seats with personal-weapon fire, Turn Out / Turn In via ACE interact to the cargo door sill (the vacated seat stays reserved), and two emergency passenger door seats #626
- S-70i: two crew chief seats and the hoist pendant seat; ships with the hoist fitted #626
- ERFS tanks attached and removed via ACE interact (toolkit plus a nearby ERFS tank object); DAPs spawn with ERFS fitted; weight and fuel capacity follow #605
- TDC Waypoint Set and Slew keybinds: drop a waypoint where the FLIR is designating (numbered from 99 downward) and slew to a waypoint; FMS NAV selection can now be cleared #615
- Simple Flight Model ground handling: the parking brake holds on slopes up to about 17 degrees and releases above 8 km/h, ground taxi with cyclic and pedals up to 20 km/h (no rearward taxi), and a Parking Brake keybind under Configure Addons > H-60 Cockpit #621
- Editor preview images for the UH-60M Slick, HH-60M MEDEVAC and S-70i #624
- View Gunner LOD in the aircraft model #626

### Changes/improvements

- Hoist control belongs to the pilots and the "(hoist controls)" door seat only; door gunners and passengers can no longer operate it, and the Stabilize Hook keybind works again #627
- S-70i classname renamed from vtx_S70M to vtx_S70i - missions and compositions that placed the old class must be updated #624
- MH-60M DAP interior cabin seating removed in favour of the aft crew station above #626
- Internal restructure: all aircraft config now lives in one addon and the HH-60 is its own addon. Server admins: the PBO set has changed, re-copy the whole mod folder rather than individual files #603 #607 #608 #609

### Known issues

- Copilot and Troop Commander seats are still loud inside - waiting on a model fix
- Under SFM the tail wheel can lift under full forward cyclic while taxiing; high-speed rolling landings behave as before

## 0.7.9


### Fixed

- Rescue hoist in multiplayer: the hook and anyone riding it now lower away from the aircraft instead of staying stuck at the cabin #576
- Engine and APU start/shutdown sounds are now heard by other players nearby, and sound playback works on servers with strict remoteExec whitelists #577 #578
- Engine systems no longer get confused when more than one aircraft is running #577
- Pilot's fullscreen FLIR now refreshes its overlay readouts (like the GEOLOCK indicator) #592
- IZLID IR laser beam draws from the correct position - pilot and copilot each get their own beam #579
- FLIR weapons page no longer floods the game log with errors on aircraft with missing or 4-pylon weapon stations #566
- Error when paging through an empty FMS page list #573
- Flight director ALT increase/decrease keybinds #561
- Rescue Hoist scroll menu showing the wrong name #563
- Script errors left behind by previously removed functions, and several config typos with in-game effects #562 #569 #572
- Internal numbering of the helicopter's texture slots so retextures apply to the right parts #565
- Autohover and countermeasure keybinds no longer work from the cabin and rear crew seats #557 #589

### Added

- Fire Laser [HOLD] and IZLID [HOLD] keybinds - active while held, off on release #580 #581 #584

### Removed

- Leftover debug text printed to players; developer-only scripts and raw texture sources are no longer packed - the mod download is smaller #564 #570 #571

## 0.7.8.1


### Fixed

- Copilot seat: cockpit interior (upper console and instruments) renders again and the get-in animation is back; the copilot's dedicated camera view is temporarily disabled until the model is updated #556
- FLIR: lock and track vehicles from every view (PiP and fullscreen, pilot and copilot); pressing lock again releases #538
- FLIR: ground points stay locked where you leave them when slewing; moving the camera while tracking a vehicle drops to a ground hold
- FLIR snapping back to the first geolock point when turning geolock off
- Flight director IAS keybind; IAS and HDG knob keybinds
- Hoist hook deployable while the hoist was hidden; hook and helper vehicles having an inventory and driver seat
- Non-DAP models able to use the IZLID
- Missing textures on the HH-60G radar and FLIR #551
- JVMF messages not showing on the leftmost MFD; empty-message check with BCE/cTab
- FMS copilot on non-MLASS models
- Pylon reassignment reliability, outboard pylon reassignment, ammo refill on pylon handover
- MITAS in pilot view, markings LOD, rotor shaft not visible #527
- Various RPT errors (abstract vtx_pylon entity, RemoteExec with 0 targets)

### Added

- IR laser (IZLID) for pilots and door gunners, keybind under H-60 Weapons
- Stabilize Hook keybind
- ACE actions to load the cabin as vehicle-in-vehicle cargo (ThingX)
- MH-60M and DAPs on the Air Control buy list
- Editor preview images for the MH models
- Copilot can use the map while in fullscreen FLIR
- ACE door actions are blocked while units or FRIES are in the doorway

### Changes/improvements

- Sound improvements: engine profiles and a new distant-sound volume curve (thanks @Aaren) #532
- ESSS and more areas retexturable; LASS default textures fixed
- Wipers can be turned off
- Increased head movement range
- Redundant CBA keybinds for hoist, MFD, FLIR slew and flight director removed in favor of the Arma keybinds; deprecated debug settings removed
- IZLID keybind text
- N key works in fullscreen FLIR but not in the cockpit, where it affects the pilot's own NODs

## 0.7.6


### Fixed

- Various RPT Spam #407, #506
- Gap in MH Model #506
- Master Caution Conditional Checks #440 - Master Caution light should now extinguish once all cautions on the CAS are cleared on their own.
- Fullscreen FLIR for Pilot #497
- Stabilize Turret keybind needing T+Ctrl instead of responding to Ctrl+T
- Improve JVMF use CBA events instead of remoteExec
- Visual glitch when smoke is behind blurred rotors
- Scripted camera crosshairs persisting

### Added

- ACE action for fold and unfold with progress bar (requires toolkit)
- Keybinds for adjusting Flight Director modes
- Windshield Wipers and Wiper Knob interaction

### Changes/improvements

- Improved Distance LODs

## 0.7.5.1

- Fixed: MFD interactions using old framework variable

## 0.7.5

- Added: Slewable Landing light and Search light, controls via keybind and interaction on collective
- Added: Ability to open and close the gunner windows when miniguns are hidden and gunner is not turned out. Windows closed blocks FFV.
- Added: Add 3DEN attribute for removing fuel probe only, not adding it
- Added: Unarmed slick version for civilian faction: S-70M
- Improved: Suspension tuned for 9000 kg mass and removed physx lod wheel mesh to prevent extreme AFM jump
- Improved: Distance LODs
- Changed: MFD values using 2.20 increased values instead of pylons
- Changed: APKWS instead of DAGR in Loadouts
- Fixed: Fuel Probe not extending unless USAF mod is loaded

## 0.7.3


### Major feature updates

- ACRE Integration
  - ICS for limited cargo seats
  - Troop Commander seats with access to ICS & personal radio booster (UH60M & MH60M)
  - Improvements to Copilots radio functionality
  - Radios no longer tied to FFCS system, in fact, please avoid using that and use the FMS instead.
- Modded Keybinds
  - Most cockpit switches
  - FLIR
  - Flight Director
  - MFDs

### Changes/fixes/improvements

- Audio
  - Various config and script improvements
  - Fix remoteExec call use
- HAAR
  - Compatibility with USAF Tankers module
  - Removed bespoke AAR Functions and KV-44 Blackfish variant
- M230/30mm
  - ACE Frag settings for the 30mm have been adjusted to stop inadvertently killing DAP Pilots
  - 30mm Ammo Config now matches the Apache Longbow Project config (they're the same weapon) 🤷
  - Removes AP variant of the M230. Ammo Config above contains an AP submunition
  - Base Class for 30mm Ammo changed
  - 30mm Tracers Removed
- M134 Minigun/Door Guns
  - Updates Tracer count to 1-in-5
  - Removes Minigun EOTech Sights
  - Fixes Minigun Burst continuing after releasing the trigger
  - Door Guns now have realistic traversal and elevation limits. Limits are the same for Turned In and Turned Out modes
- AI Engagement
  - AI should now target the helicopter (more) appropriately. As of this build, most vehicles will engage the helicopter now. Only infantry that will engage the aircraft are AA and AT Launcher Rifleman.
- Virtual Garage/Editor
  - Removed Broken "Remove Cockpit Door"  Garage Option | Replaced with Individual "Hide L/R Cockpit Door" Option
  - Added "Close L/R Cabin Door" Garage Option
  - UH Variants spawn with cabin doors closed
  - Removed Garage Options to Add/Remove MH/HH-Specific Parts to all variants (with exception of the ERFS Tank). In-game removal of the Probe remains unchanged.
  - Added the different variants to the Virtual Garage
  - Removed the OPFOR Variants of the aircraft
- MFD/Interaction
  - Topo Maps for the TAC uploaded at 4k as a temp fix for 8k not working
  - Removed ACE LST Function to avoid confliction with the MFD-Based LST Feature
  - Fixed Help UI showing up unwantedly on seat swap
  - Fixed Interaction setup not running on seat swap
  - Fix IVHMS Scroll Wheel action not displaying when no battery power is applied
  - JVMF Delete Message function added
  - Skis can be added via ACE
- Miscellaneous
  - ACE/CBA Minimum Version Requirement added after missile guidance update
  - Changes to some weird spellings
  - MEDEVAC Variant renamed to HH-60M
  - Transferred Debug settings from Framework Addon Options to the H60 Addon Options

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
