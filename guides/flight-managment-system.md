---
title: Flight Managment System
lead: "Contains information regarding the helicopter such as waypoints, fuel quantity and munition count"
---

The kneeboard present on the Blackhawk contains checklists for start-up and shut-down of the helicopter, mission systems data, navigation data, weapons systems data, fuel data and HMD options.

The first page of the ***F***light ***M***anagament ***S***ystem (FMS) looks like the following,

![Figure 1 : Main Menu]({{ '/images/uh60m/guides-flight-managment-system-496d5e9f24.png' | relative_url }})

***COMMS*** will be designed to give information regarding the radios and their channels. Requires ACRE.

For the FMS to be displayed, *GEN 1* and *GEN 2* have to be turned on.

## Navigation System

![Figure 2 : Navigation System]({{ '/images/uh60m/guides-flight-managment-system-47f84a45bb.png' | relative_url }})

This works in conjuction with MicroDAGR from ACE, location names from the MAP, waypoints set by via the TAC MAP and JVMF.

It displays the waypoint name, heading (***HDG***), distance, time of flight (***TOF***) and time. The waypoint name is displayed over the ***TOF*** text.

To import waypoints from MicroDAGR, proceed to the ***M-DAGR IMPORT*** button where a warning message will appear. Accept that and all waypoints in the MicroDAGR will appear as waypoints in the Navigation System. Currently, the process has to be repeated if a waypoint is added or modified or deleted. It does not automatically update.

The waypoints can also be set to change automatically to the next waypoint via the warning screen. The current waypoint will automatically change to the next waypoint when the helicopter is within a certain distance of the current waypoint.

The waypoints list will automaically update when waypoints are set from the JVMF page or the TAC MAP. The MicroDAGR is updated when waypoints are set from the JVMF page.

Members of the same group can view and modify waypoints.

The ***TGT*** bezel key geolocks the FLIR to the current waypoint. The ***SEND*** bezel key sends the current waypoint information to the JVMF page.

The navigation system and ND page are linked via the waypoints. Changing the waypoint in either is reflected in both areas.

## Mission System

The Mission System page contains information regarding the helmet mounted display, weapons system information and radar information. Currently the radar page just exists with text and has no relevance with the working of the helicopter.

### *H*elmet *M*ounted *D*isplay (HMD)

The helmet mounted display is activated from this page. Both metric and imperial HMDs are displayed with full and decluttered options for each.

The brightness of the HMD is changed via the ***DIM*** and ***BRT*** bezel keys. The default brightness is set to 60%.

![Figure 2 : Hemlet Mounted Display (HMD) Information]({{ '/images/uh60m/guides-flight-managment-system-ef8f3c0ab3.png' | relative_url }})

To change the colour of the HMD and the default brightness, the player will have to access the UH-60M addon options. Currently the default values are,

1. RED -> 0.08
2. GREEN -> 0.61
3. BLUE -> 0.04
4. Brightness -> 60%

### Weapons

This page contains the weapon types, the ammunition count for each weapon, and the number of countermeasures present in the helicopter. Currently the countermeasure program is shown as BURST even though the program may be set to SINGLE by the pilot.

![Figure 4 : Weapons System Page]({{ '/images/uh60m/guides-flight-managment-system-84589417d6.png' | relative_url }})

## Fuel

This page displays the amount of fuel present in the helicopter (***FUEL QTY***), fuel consumption rate in pounds\[LBS] per minute (***FUEL CONSUMPTION***), total flight time remaining (***TIME REMAINING***) and the range with the current fuel quantity and fuel consumption rate (***RANGE***).

![Figure 5 : Fuel Systems Page \[No Probe\]]({{ '/images/uh60m/extra-899de03545.png' | relative_url }})

If the helicopter has a probe for air-to-air refueling (AAR), the state of the probe can changed via the ***PROBE*** bezel key. It has two states ***RETRACTED*** and ***EXTENDED***.

![Figure 6A : Retracted Fuel Probe]({{ '/images/uh60m/guides-flight-managment-system-d081588479.png' | relative_url }})

![Figure 6B: Extended Fuel Probe]({{ '/images/uh60m/guides-flight-managment-system-57ec0bd382.png' | relative_url }})

## Checklists

This page contains two sub-pages, a Startup checklist and a shutdown Checklist. The keys needed to be pressed will light up with a number sequence to keep track with the checklist.

### Startup

The fisrt page is the checklist for switching on the APU for the helicopter. The second page is for switching on the engines for the helicopter.

![]({{ '/images/uh60m/guides-flight-managment-system-7ca718ffee.png' | relative_url }})![]({{ '/images/uh60m/guides-flight-managment-system-9dc0647a6f.png' | relative_url }})

### Shutdown

The first page is for turning off the engines, or bringing the helicopter to an idle state. The second page is for a complete shutdown for the helicopter.

![]({{ '/images/uh60m/guides-flight-managment-system-5aac9f320e.png' | relative_url }})![]({{ '/images/uh60m/guides-flight-managment-system-35869dda1f.png' | relative_url }})

