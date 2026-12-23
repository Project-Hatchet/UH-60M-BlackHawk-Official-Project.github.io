---
title: Forward Looking InfraRed Camera
lead: "Forward Looking InfraRed Camera -> FLIR"
---

### Starting Page <a href="#s8eq495y0l39" id="s8eq495y0l39"></a>

![Figure 1 : Starting page of any blackhawk equipped with a FLIR]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-030d0cb3ad.png' | relative_url }})

To deploy the FLIR, press the ***DEPLOY*** bezel key. It takes 25 seconds to deploy the FLIR. Even in full screen mode, the FLIR will be unusable unless deployed.

The FLIR page can only be accessed when the MFD is switched to the TAC map page.

### Default Page <a href="#id-9r12vgluzxa1" id="id-9r12vgluzxa1"></a>

<figure><img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-7159cfa596.png' | relative_url }}" alt=""><figcaption><p><em><strong>Figure 2 : Default FLIR PAGE</strong></em></p></figcaption></figure>

The default page of the **FLIR MFD**.

There are two tapes,

1. The one along the top edge showing the horizontal deviation from the nose of the helicopter, ranging from -90 to +90. In Figure 2, it is showing *-27*. The number in the box above the tape denotes the magnetic heading of the helicopter.
2. The one along the left edge showing the vertical deviation from the nose of the helicopter ranging from +40 to -90. In Figure 2, it is showing *-10*.

***SLEW WAYPT*** slews the FLIR to the currently selected waypoint. This waypoint can be chosen from either the NAV page in the FMS or the **ND MFD**.

***CREATE WAYPT*** creates a waypoint from the location the FLIR is looking towards. Waypoints created from the FLIR follow the format *\[TGT] \[number] \[name of player who created it]*.

![Figure 3 : Grid Distance text]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-f1e6ddb5d0.png' | relative_url }})

The text right below the horizontal deviation tape as shown in Figure 3 denotes the following from left to right,

1. Distance to point under FLIR crosshair.
2. 100km x 100km grid Military Grid Reference System (MGRS) coordinates. Changes as per map.
3. Longitude grid reference.
4. Latitude grid reference.
5. Waypoint name if there is a waypoint under the crosshair.

LRFD(Laser Range Finder / Designator)and LST(Laser Spot Tracker) denote the laser code of the Laser target Desingatorand the laser spot tracker.

The laser codes are represented by “Channels” ranging A-F. Where A is 1111, and F is 1116. The laser codes associated with the channel can also be viewed on the LSR MENU page.

There are two bezel keys, ***WPNS MENU*** and ***LSR MENU*** which lead to the weapons page and laser page respectively.

If the FLIR camera is geolocked, the text *GND STAB* will appear below the grid and distance text. *GND STAB* stops when the FLIR is pointed above the horizon.

If the laser is on, a flashing text *LRD LASE DESG* will appear beside the *GND STAB* text.

When point tracking a target, a *PNT TRK* indicator will appear. From the co-pilot seat in full screen, the FLIR camera will be stuck at the point where it captured the target. *PNT TRK* can only be done from PiP screen.

For reference of all text, refer figure 4.

![Figure 4 : Ground Stabilisation, Point Tracking and Laser Designator status]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-9d7a7ac3ed.png' | relative_url }})

The vision modes can be changed using the Vision Mode(Vehicle) keybind set within the base game controls, default *Right Ctrl + N*. This binding can be found at *Vision Mode (Vehicle)* under *Common* control keybindings. Normal vision, night-vision, black-hot and white-hot thermal modes are included.

To control the camera in *PiP* mode, keybinds have to be set by the player. If using a HOTAS, define Custom controls, or directly bind using a keyboard.

The camera in *PiP* mode can also be controlled via mouse, but the *FLIR Slew Aim* keybind has to be set first. After pressing the set keybind, the mouse input will be transferred to the camera and upon release back to the game. The keybind can be found under *UH-60M Blackhawk* in *Addon Controls*.

Slewing the FLIR using the Helmet Mounted Display (HMD) is currently broken.

### Laser Menu Page <a href="#imamzrq1fp8" id="imamzrq1fp8"></a>

![Figure 5 : Laser Menu Page]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-13f38d9cbb.png' | relative_url }})

The Laser Menu page is accessed from the ***LSR MENU*** bezel key.

This page changes the code of the laser designator of the Laser Target Designator via the ***LRFD CHAN*** bezel key. There are the following 6 codes with the ACE interpretation,

1. A : 1111
2. B : 1112
3. C : 1113
4. D : 1114
5. E : 1115
6. F : 1116

There is a table displayed in the Laser Menu Page showing the relation between channel and laser code.

The laser menu allows us to control the Laser Spot Tracker, a feature of the FLIR pod that allows us to search for laser designators.

To change the laser spot tracker channel, use the ***LST CHAN*** bezel key. The same codes as in the laser designator are used. The LST has two modes to search for lasers, which are changed via the ***LST MODE*** bezel key. This key will let you cycle through the following settings:.

1. *OFF* : The camera does not search for any laser source.
2. *MANUAL* : The FLIR will look for lasers with the specified laser code (*LST CHAN*) within the field of view of the FLIR, but the player keeps control over the FLIR pod’s direction.own.
3. *AUTO* : The camera starts an automated scan in a 60 degree horizontal arc and -15 degree vertical arc from the nose of the helicopter. If the laser is found, it will automatically lock itself to the location from where the laser is emanating.

Once a laser is found by the LST, the FLIR will direct itself at the laser, but it will not keep tracking the laser after it has been found.

***DCLT PAGE*** returns the user to the default page of the **FLIR MFD**.

### Weapons Page <a href="#id-7ny1hga9v3sg" id="id-7ny1hga9v3sg"></a>

![Figure 6 : Weapons Menu Page]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cbdb6becdd.png' | relative_url }})

The Weapons Menu Page is accessed from the ***WPNS MENU*** bezel key. It displays the weapons present on the helicopter which can be controlled by the pilot or the co-pilot. The number of countermeasures available is also shown on this page.

The currently selected weapon’s system has an inverted red triangle over it. In Figure 6, it is on the hellfires.

If an AGM-114 Hellfire is selected, the following bezel keys become available to configure it: ***PRI CHAN*****,** *******ALT CHAN*****,** *******TRAJ*****,** and ***ACQ***.

The ***PRI CHAN*** denotes which laser channel the seeker on the missile is looking for. If the seeker channel and the laser channel match, there will be a solid border white box as shown in Figure 6. If not then there will be a smaller dotted border box. The missile will only seek the ***PRI CHAN*** laser channel and none other.

***ALT CHAN*** is a backup channel stored within the missile. To switch to it, ***PRI CHAN*** has to be cycled to it. The moment ***PRI CHAN*** and ***ALT CHAN*** laser channels match, ***ALT CHAN*** decreases by one in a loop.

For example if ***ALT CHAN*** is on B and ***PRI CHAN*** switches from A to B, ***ALT CHAN*** will switch to A while ***PRI CHAN*** will remain on B.

The same thing happens when ***ALT CHAN*** is being switched just that ***PRI CHAN*** will decrease by one.

***TRAJ*** bezel key changes the flight profile of the laser-guided missile. There are three options with the common faction being travelling in a straight line from the helicopter,

1. DIR : It continues in the same direction until it spots a laser.
2. LO : The missile climbs 750m above the pilot while maintaining direction
3. HI : The missile climbs 1000m above the pilot while maintaining direction.

LO and HI are designed to be used when firing Lock-On-After-Launch (*LOAL*), and will not work at close range due to the missile climbing to altitude before starting its search for a target. When attacking a target, the missile will fly a *top attack profile* in all trajectories.

The ***WPN CNTRL*** bezel key displays the weapons control page which allows the pilot and co-pilot to reconfigure control of pylon weapons.

The ***DCLT PAGE*** bezel key displays the default page and the *LSR MENU* displays the Laser Menu page

The *REMOTE* text appears at the bottom left of the weapons control page when the seeker head channel of the Hellfire does not match the laser code of the helicopter.

### Hellfire launch symbology <a href="#hd3wobpx9o74" id="hd3wobpx9o74"></a>

The symbology for the launch constraints is as follows,

1. big box with solid border indicates a LOBL launch (meaning it's found a laser already), and you are within the launch constraints (*20 degrees*)
2. big box with dotted border indicates a LOBL launch, but you are outside the launch constraints
3. small box with solid border indicates a LOAL launch (the hellfire does not see a laser) and you are within the launch constraints (*7.5 degrees*)
4. small box with dotted border indicates a LOAL launch, but you are outside the launch constraints

The launch constraints are displayed relative to your acquisition source(which currently can only be your FLIR). If you want to use the launch constraints on a LOAL shot, you can create a waypoint on the target, then slew your FLIR to that waypoint, this will let you reliably do LOAL engagements.

LOAL constraints will also work without creating a waypoint by just slewing the FLIR manually in the direction of the target from the helicopter.

After launching, the symbology will show as out of constraints and there will be a *MSL NOT READY* indicator as the system prepares the next missile as shown in Figure 7.

![Figure 7 : Missile Not Ready message on the FLIR.]({{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-d48df47da3.png' | relative_url }})

The FLIR grid tape will include an estimated time of flight after launch in the format of *HF TOF = xx*

### Weapons Control Page <a href="#s9nue7ya27ag" id="s9nue7ya27ag"></a>

<figure><img src="{{ '/images/uh60m/guides-multi-functional-displays-forward-looking-infrared-camera-cf1675a456.png' | relative_url }}" alt=""><figcaption><p><em><strong>Figure 8 : Weapons Control Page</strong></em></p></figcaption></figure>

The Weapons Control Page is accessed from the ***WPN CTRL*** bezel key present on the Weapons Menu Page.

The Weapons Control Page allows the pilot and copilot to reconfigure the controls of the pylon weapons. For the respective pylon click on either ***PILOT*** or ***COPILOT*** bezel keys. By default the pylon weapons control’s are with the pilot.

The laser and guns can only be controlled by the pilot.

The ***RETURN*** bezel key displays the Weapons Page.

