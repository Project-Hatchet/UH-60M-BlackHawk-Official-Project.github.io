---
title: Startup
lead: "The numbering is slightly off due to the hints, but the numbers in the bracket **(0)** represent the actual numbering"
---

> Keep the EICAS page on during Startup. Messages regarding the state of the helicopter appear there.
{: .note}

1. **(1)** Switch on ***GEN 1*** and ***GEN 2.***
2. **(2)** Switch on ***BATT 1*** and ***BATT 2***.
   1.  **(2a)** The 3rd MFD will switch on to the EICAS Page 

> Check for any warning or error message displayed on the EICAS.
{: .note}

1. **(3)** Enable ***FUEL PUMP*** to ***APU BOOST***.
2. **(4)** Switch on ***APU CONT***.

> Wait for the APU to switch on. This can be verified by viewing the status ***APU ON*** on the EICAS page. It takes about 3-4 seconds for the APU to start.
{: .note}

1. **(5)** Switch on APU GEN.

> ***APU GEN ON*** status message will appear on the EICAS page.
{: .note}

1. **(6)** Switch on ***STBY INST*** switch.

> This will enable the ESIS. The boot sequence will take approximately 40 seconds to complete.
{: .note}

> Before starting engine, make sure the ***PARKING BRAKE*** is ***ON***.
{: .warning}

> At this point all the MFDs are booted up, so the pilot can input their navigation waypoints into the FMS, set up the MFDs as per their requirement and set up their comms channels.
{: .note}

1. **(7)** Switch on ***IGNITION KEY***.
2. **(8)** Set ***AIR/SCE HT/STRT*** to ***APU***.

> 1. **(8a)** This allows the engines to be started using the APU.
> 2. **(8b)** The second option, ***ENG***, allows the pilot to start the other engine with the currently running engine.
{: .note}

> Currently both engines can be started simultaneously or one-by-one by the pilot.
{: .note}

1. **(9)** Set ***FUEL SYSTEM 1*** and ***FUEL SYSTEM 2*** to ***DIR***.

> 1. **(9a)** ***DIR*** setting sends the fuel from the first tank to Engine 1 only and correspondingly for the second fuel system. 
> 2. **(9b)** ***XFD*** sends it to both. For ***XFD*** setting to take effect the ***FUEL BOOST PUMP*** switches need to be on.
{: .note}

1) **(10)** Press the ***Engine Starter*** Switch for Engine 1 and Engine 2.

> Wait for NG to reach 20%, before proceeding to the next step.
{: .warning}

> Make sure your throttle is set to ZERO, otherwise Arma will read it and increase torque to match your collective value. This will cause the helicopter to overtorque damaging the main rotor.
{: .warning}

1. **(11)** Set ***ENGINE 1 POWER CONT*** and ***ENGINE 2 POWER CONT*** to ***IDLE***.

> 1. **(11a)** Keep an eye on Power Turbine Speed(NP1) and Turbine Gas Temperature(TGT) values in the EICAS page. Monitor for a positive increase in their values.
> 2. **(11b)** At 52% NG, the starter caution will disappear and the engine becomes self-sustaining. The red ***X*** will disappear for the engine(s).
{: .note}

> Do not takeoff with the Engine Power levers at ***IDLE*** otherwise the helicopter will fly backwards.
{: .warning}

1. **(12)** Set ***ENGINE 1 POWER CONT*** and ***ENGINE 2 POWER CONT*** to ***FLY***.
2. **(13)** After all values in the EICAS page have stabilised, set ***APU CONT*** to ***OFF***.
3. **(14)** ***AIR/SCE HT/STRT*** can be set to ***OFF*** after takeoff.

