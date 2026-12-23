---
title: Flight Director Panel
lead: "The autopilot for the UH/MH-60 Blackhawk"
---

### Flight Director Panel <a href="#gcl9q8s0pbsy" id="gcl9q8s0pbsy"></a>

![Figure 1 : Flight Director Panel]({{ '/images/uh60m/guides-flight-director-panel-665984f3ea.png' | relative_url }})

This panel contains the autopilot functionality of the H-60.

The following table contains the maximum and minimum values for the panel

| Label | Description                    | Minimum Value | Maximum Value |
| ----- | ------------------------------ | ------------- | ------------- |
| RALT  | Radar Altitude Hold            | 0             | 1000          |
| ALT   | Barometric Altitude Hold       | 0             | 20000         |
| ALTP  | Barometric Altitude Pre-Select | 0             | 20000         |
| IAS   | Indicated Air Speed Hold       | 0             | 200           |
| HDG   | Heading Hold                   | 0             | 359           |

To activate any function, press the button right under that functionality. The knobs change the values for that function. Clockwise to increase and counter-clockwise to decrease. Each knob has a value change of 5 when being turned.

> All values are in Imperial units, feet and knots.
{: .note}

Pressing a knob changes the value to the current reading for that respective function. For example, pressing the ALT knob at 545ft ASL, will change the value to 545. Pressing the knob does not activate the functionality. The values can be changed even when the function is active.

The values can be changed by both the pilot and co-pilot. The settings are synchronised between both flight director panels, allowing the copilot to control the flight director for the pilot.

> When not careful, the helicopter can overtorque or crash when using the flight director. It is expected that the pilot still monitors the aircraft when FD is in use.
{: .warning}

**Radar Altitude Hold (RALT)**

This sets the AGL height which the helicopter will maintain. There is some offset between the Radar altimeter and the RALT. The RALT mode does not have any predictive features, so it cannot compensate for upcoming terrain, making it dangerous to use at low altitude in rough terrain.

Above 1000 feet AGL, RALT will cease to work.

**Barometric Altitude Hold (ALT)**

This allows the helicopter to hold an ASL altitude.

**Barometric Altitude Pre-Select (ALTP)**

The ALTP mode allows the pilot to pre-set an altitude to hold, without having the autopilot fly to it. For example, if the pilot is on the ground, and enables ALTP with a setting of 1000, it will not do anything until the pilot manually flies the blackhawk to 1000ft ASL, at which point the ALT mode will hold it at that altitude.

> When using the altitude based autopilot modes on SFM, you may experience intense upwards or downwards force when disabling them - this is an issue that will hopefully be fixed in a future update.
{: .warning}

**Indicated AirSpeed Hold (IAS)**

Maintains airspeed at the value set. Use with care, as the helicopter can crash or overtorque itself using this. This function is not available in AFM.

**Heading Hold (HDG)**

Steers to and maintains a heading. The helicopter will try to turn using both the tail rotor and bank turns to achieve the desired heading, when the heading is held it will try to keep itself level and minimise sideways drift. This function is not available in AFM.

**FMS Couple (FMS)**

Changes and holds the desired track to the currently selected waypoint. The HDG and FMS cannot be used at the same time. It is either or. The HDG key does not change to the desired track for the waypoint when FMS Couple is activated.

HDG and FMS cannot be used simultaneously. Only either or.

**Hover Hold (HVR)**

This maintains the helicopter in an automatic hover-state. Exactly like the Auto-Hover system in base game Arma.

IAS and HVR cannot be used simultaneously. Similar to the FMS and HDG.

