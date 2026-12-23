---
title: EICAS Error and Warning Messages
lead: All EICAS error and warning messages.
---

<figure><img src="{{ '/images/uh60m/guides-multi-functional-displays-engine-instrument-caution-advisory-system-eicas-error-and-warning-messages-092956a373.png' | relative_url }}" alt="All errors displayed"><figcaption><p><em><strong>Figure 1 : All Errors Displayed</strong></em></p></figcaption></figure>

* **GEN 1 FAIL** and **GEN 2 FAIL**

  Denotes failure of Generator’s 1 and 2. They convert the mechanical energy of the engine into electrical energy. If this fails, the helicopter is flying purely on battery power. GEN 1 and 2 need around 97% NR to work, and as such the fail indicator will be displayed during startup.<br>
* **HYD PUMP 1 FAIL** and **HYD PUMP 2 FAIL**

  Denotes failures of the hydraulic pumps. The hydraulic pumps are used to control the flight surfaces of the helicopter reducing the need for sharp movements of the cyclic and pedals.<br>
* **CHIP ENGINE 1** and **CHIP ENGINE 2**

  Denotes an engine failure. There is a magnet near the engine which detects the number of metallic chips flailing around in the engine. As the number of metallic chips increases the damage to the engine increases. Something similar to how a gearbox chip detector works.<br>
* **CHIP MAIN MDL SUMP**

  Excess metallic chips are detected in the gearbox for the main rotor. This indicates that the gears are taking damage and are losing their grooves, effectively disconnecting the main rotor from the transmission.<br>
* **MAIN XMSN PRES**

  Decrease in the transmission pressure.<br>
* **HULL INTEGRITY CRIT**

  Denotes if the hull has taken damage due to stress or armaments.<br>
* **T/R SERVO 1 FAIL**

  Denotes if the servo used to control the pitch of the rotor blades has failed. The servo converts the pedal inputs from the pilot into inputs for the tail rotor via cables.<br>
* **T/R QUAD FAIL**

  This error code pops up if the quadrant cable which maintains the tail rotor’s pitch in case of a tail rotor cable break cannot centre the tail rotor servo.

  \
  This in conjunction with **MAIN XMSN PRES** and **T/R SERVO 1 FAIL** denotes a total tail rotor failure.<br>
* **APU FAIL**

  This is not currently implemented.<br>
* **LEFT STN HANG** and **RIGHT STN HANG**

  Denotes whether the left or right pylon (station) has taken damage. There is currently no gameplay effects to this type of damage.<br>
* **ENG 1 STARTER ON** and **ENG 2 STARTER ON**

  These two appear when their respective buttons are pressed and will disappear when their respective engine reaches 52% NG speed.<br>
* **STBY INST NOT ARMD**

  Denotes that the STBY INST has not been turned on.<br>
* **CMWS FAIL**

  Denotes that the Radar Warning Receiver has failed. The RWR overlay on the ND page will be disabled.<br>
* **FLIR FAIL**\
  Denotes that the FLIR has stopped working. The FLIR will not be usable in either PiP or fullscreen mode by the pilot or co-pilot. The FLIR MFD displays a static screen.

