---
title: FAQ and Troubleshooting
lead: "Common questions about setting up, starting and flying the Hatchet H-60, with links to the full description."
keywords: [faq, troubleshooting, help, problems, questions, keybinds reset, labels, collective, parking brake, tail wheel, apu, accumulator, start fails, hmd, flir, weapons, mlass, not implemented]
---

## Setup

<span id="not-listed"></span>**The aircraft is not in the editor.**
A required mod is not loaded. The H-60 needs CBA A3, ACE3, the Hatchet Framework and BradMick's HeliSim 1.6.1 or later. Look under **BLUFOR > NATO > Hatchet H-60**; the S-70i is a civilian aircraft. See [Installation]({{ '/getting-started/installation/' | relative_url }}).

<span id="reset"></span>**My settings and keybinds are gone after the update to 0.8.0.**
This happens once. Every identifier moved from `vtx` to `hct`, so the H-60 addon settings and keybinds went back to their defaults. Set them again. See [Installation]({{ '/getting-started/installation/' | relative_url }}#upgrading).

<span id="where-binds"></span>**I cannot find the H-60 keybinds.**
They are in the game's own controls menu, **Options > Controls**, in the categories that start with **H-60**, in **UH-60 HeliSim Cockpit Controls** and in **HeliSim Flight Controls**. None is under **Configure Addons** any more. See the [Keybind Reference]({{ '/reference/keybinds/' | relative_url }}).

<span id="cockpit-switches"></span>**How do I work the cockpit switches?**
Look at a switch and press **Interact** (<kbd>F</kbd> by default) for a button, or **Previous Setting** and **Next Setting** (mouse wheel by default) for a switch, lever or knob. This works in first-person view only. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#cockpit).

<span id="labels"></span>**The cockpit labels do not appear.**
Check that you are in first-person view and that the Hatchet Framework is loaded. If they stopped appearing during a mission, use the **Redraw Interactions** action in the scroll-wheel menu. In **Addon Options > Hatchet Vehicle Framework**, **Label Text** must not be set to No Labels.

<span id="body"></span>**My own body blocks the lower console.**
Turn **Help Mode** on (<kbd>Left Ctrl</kbd>+<kbd>H</kbd> by default) and use the **Toggle player body** point in front of you. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#help-mode).

<span id="hotas"></span>**Can I bind switches to a HOTAS or a button box?**
Yes, for the start-up controls. **UH-60 HeliSim Cockpit Controls** has one bind for each position of each switch and lever used in the start. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#switch-panels).

<span id="server"></span>**The server does not load the mod after the update.**
The PBO set and the file names changed in 0.8.0. Delete the old mod folder on the server and copy the new one whole.

## Start-Up

<span id="start"></span>**How do I start the aircraft?**
From the cockpit, with the [Start-Up]({{ '/flying/startup/' | relative_url }}) procedure. The Simple Startup setting is gone, and there is no supported automatic start in 0.8.0. The **Automatic Engine Startup (DEV)** action that comes with **Developer Mode** is a developer tool.

<span id="apu"></span>**The APU does not start.**
The batteries must be **ON**, **Fuel Pump** must be at **APU BOOST**, and the No.1 tank must hold fuel. The APU accumulator must hold at least 2400 psi at the moment you set **APU CONT** to **ON**.

<span id="apu-fail"></span>**`APU FAIL`{: .mpd} shows and the APU does not start again.**
One APU start uses the accumulator's charge, and a failed start uses up what was left. Set **APU CONT** to **OFF**, set both batteries **OFF**, and have a crew member in a cabin seat use the **Hand Pump APU Accumulator** ACE self interaction. **Check Accumulator Pressure** reads the pressure. See [Electrical, APU and Hydraulics]({{ '/aircraft/electrical/' | relative_url }}).

<span id="starter"></span>**I press the starter and Ng stays at zero.**
A starter needs bleed air and ignition: **AIR SCE** at **APU** with `APU ON`{: .mpd} showing, and **Engine Ignition** at **ON**. The engine's **FUEL SYS** lever must not be at **OFF**.

<span id="ng-hangs"></span>**Ng holds near 25% and TGT does not rise.**
The **ENG PCL** is still at **OFF**. Set it to **IDLE**.

<span id="pcl"></span>**An ENG PCL does not go to FLY.**
The **Rotor Brake** is **ON**, or the other engine is still starting.

<span id="cautions"></span>**The EICAS is full of cautions before the start.**
With the rotor stopped, the generator, hydraulic pump and servo cautions are normal. They go out as the rotor comes up to speed. See [Start-Up]({{ '/flying/startup/' | relative_url }}) and [EICAS Messages]({{ '/displays/mfd/eicas-messages/' | relative_url }}).

## Flight

<span id="keys-dead"></span>**The flight controls do not respond.**
The H-60 flies on HeliSim, which has its own binds in **HeliSim Flight Controls**. Bind your stick, pedals and throttle there. On each axis HeliSim follows the bind you used last. See [Controls and Bindings]({{ '/getting-started/controls/' | relative_url }}#flight-controls).

<span id="cannot-fly"></span>**The engines run but the aircraft does not lift off.**
Check that both **ENG PCL** levers are at **FLY** and that Np and Nr are at 100%. Check that the collective is bound: **Keyboard Collective Up / Down** for keys, **Collective Up / Down** for a throttle axis. Press <kbd>Ctrl</kbd>+<kbd>I</kbd> to see what your controls are doing.

<span id="wont-taxi"></span>**The aircraft does not move or turn on the ground.**
The parking brake is set and the tail wheel is locked when the aircraft spawns. Release the brake with the **Parking Brake** handle or the **Parking Brake - Release/Set** bind, and unlock the tail wheel with the **Tail Wheel - Unlock/Lock** bind. The tail wheel lock has no cockpit switch and no indication in 0.8.0. With the parking brake set and the collective low, the pitch keys do nothing on the ground.

<span id="brakes"></span>**Where are the wheel brakes?**
The parking brake is the only wheel brake. There are no toe brakes.

<span id="drift"></span>**The aircraft hangs left side low in the hover.**
This is normal. A steady hover sits about 2.4 degrees left side low. If you hold the aircraft level, it drifts sideways.

<span id="force-trim"></span>**Do I need Force Trim on the keyboard or the mouse?**
No. The trim follows on its own after you release the controls. **Force Trim** is for HOTAS and gamepad sticks.

<span id="attitude-hold"></span>**The Attitude Hold bind does nothing.**
The attitude hold is always on in flight in the H-60. The **Altitude Beep Up** and **Altitude Beep Down** binds also do nothing in this aircraft.

<span id="altitude-hold"></span>**The altitude hold drops out.**
It engages only within 200 ft/min of level flight. It drops out when you move the collective about 5% from where it was when you engaged, and when engine torque reaches 98%. There is no light or message for this hold in 0.8.0. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

<span id="afcs-panel"></span>**The AUTO FLIGHT CONTROL panel switches do not move.**
They cannot be operated in 0.8.0. SAS, trim and the attitude hold run on their own whenever the aircraft has DC power and hydraulic pressure. The stabilator is automatic, with no manual control. See [Flight Control Modes]({{ '/flying/flight-control/' | relative_url }}).

<span id="vrs"></span>**The camera shakes and the aircraft sinks in a steep approach.**
That is vortex ring state: a descent of more than about 2,000 ft/min below about 24 kt. Lower the nose to gain airspeed. **Enable VRS Warning** in the HeliSim settings shows a message when it starts. See [HeliSim Flight Model]({{ '/flying/flight-model/' | relative_url }}).

<span id="arma-fm"></span>**Does the Advanced Flight Model setting matter?**
No. Arma's Advanced and Standard flight models are not used, and the old Simple Flight Model Plus is gone.

## Displays, Sensors and Weapons

<span id="hmd"></span>**How do I turn the helmet display on?**
On your FMS: **MSN SYS**, then **HUD**, then **IMPERIAL ON** or **METRIC ON**. **HMD Default Mode** in the addon settings selects the mode it starts in. See [Helmet Display]({{ '/displays/hmd/' | relative_url }}).

<span id="hmd-mode"></span>**My HMD default mode is gone.**
The decluttered modes were retired in 0.8.0. If your default was one of them, set **HMD Default Mode** again.

<span id="flir-which"></span>**My aircraft has no FLIR.**
The UH-60M Blackhawk, the UH-60M Slick, the HH-60M MEDEVAC and the S-70i have no FLIR. See [Variants and Customisation]({{ '/aircraft/variants/' | relative_url }}).

<span id="flir-control"></span>**I cannot slew the FLIR.**
Only the pilot and the copilot can control it, and only one of them at a time: whoever opens the fullscreen view first has control, and a hint names that pilot. See [FLIR]({{ '/targeting/flir/' | relative_url }}).

<span id="flir-lock"></span>**Where is the FLIR lock key?**
It is the base game's turret stabilisation control (<kbd>Ctrl</kbd>+<kbd>T</kbd> by default). The mod adds no key of its own for it.

<span id="copilot-camera"></span>**How does the copilot open the fullscreen FLIR?**
With the **Copilot Camera** bind in **H-60 FLIR**. It has no default key.

<span id="weapons-dead"></span>**The weapon keys do nothing.**
The fire, laser designator and **Next Weapon** keys work from the pilot and copilot seats only, and only with Master Arm set to arm. See [Master Arm and Weapon Selection]({{ '/weapons/arming/' | relative_url }}).

<span id="zoning"></span>**Can I zone rockets or select a weapon for each zone?**
Not implemented yet in 0.8.0. See [Rockets]({{ '/weapons/rockets/' | relative_url }}).

<span id="mlass"></span>**Where is the MH-60M DAP MLASS?**
It was retired in 0.8.0. A mission that placed one gets a regular MH-60M DAP.

## Crew and Missions

<span id="hoist"></span>**Who can work the hoist?**
The pilot, the copilot and the hoist operator. A passenger in the "(hoist controls)" seat does not get hoist control by sitting there. See [Hoist, Rescue and Cargo]({{ '/mission/hoist/' | relative_url }}).

<span id="old-missions"></span>**Do missions made before 0.8.0 still work?**
Yes. The old `vtx_` classnames are hidden aliases of the new `hct_` ones. See [For Mission Makers]({{ '/mission/editor/' | relative_url }}).

<span id="bugs"></span>**Where do I report a bug?**
On the [Project Hatchet Discord]({{ site.links.discord }}). The [IVHMS]({{ '/displays/mfd/ivhms/' | relative_url }}) page shows version and mod information that helps with a report.
