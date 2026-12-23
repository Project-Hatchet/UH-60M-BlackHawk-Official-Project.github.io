---
title: Simple Flight Model Plus
---

***S***imple ***F***light ***M***odel Plus -> SFM+

## Videos

[Watch video](https://www.youtube.com/watch?v=7eQ-830Hf1M)
[Watch video](https://www.youtube.com/watch?v=3TTOtqOpiuM)
[Watch video](https://youtu.be/k7Fk_QagysA)
## Overview

Simple Flight Model Plus(SFM+) is an extension of the Simple Flight Model(SFM) present in the base game. Realistic torque limits and engine readouts are added to the base flight model. It also takes into account the weight of the helicopter, passengers and their kit, fuel and ammunition of the helicopter. The centre of gravity depends upon the airframe. 

The stabilator maintains a trimmed flight when there is no input from the collective.

## Flight Model Characteristics

### Torque

The collective value is not equal to the torque being provided by the engines. The torque changes with the collective but there is no one-to-one relation between them. The torque being supplied by the engines is to maintain a constant main rotor RPM.

The attitude of the helicopter changes the torque values required to maintain a stable flight. As the helicopter transitions into effective translational flight, the troque decreases, so the pilot has to decrease the collective to maintain height. 

Over torquing will cause a loss of main rotor RPM. It will no longer damage the main rotor or engine.

The helicopter has higher chances of over-torquing at a higher altitude.

#### Main Rotor RPM

The main rotor RPM is now modelled in SFM+ and AFM. The NR values and the actual speed of the main rotor are now approximately the same. The drop in main rotor RPM when over-torquing is modeled from here.

### Stabilator

The stabilator helps the helicopter maintain a trimmed flight at 70, 90 and 120 knots. It applies a force on the tail to maintain a pitch down of 3-5 degrees, but with no change in altitude. The force tricks the engine into thinking that the model is rotated 3 degrees forward, so SFM creates a constant forward thrust.

### Weight

The weight of the helicopter along with the passengers, fuel and ammunition changes how much collective is required to get the helicopter moving. In a few condition, the helicopter may not take-off without over-torquing the engine. For example a fully loaded DAP with passengers in it may require a rolling take-off.

Sling loaded cargo's weight is also taken into consideration when calculating the amount of torque required to fly the helicopter.

### Centre of Gravity

Currently the centre of gravity is in a fixed position. It depends upon the shape of the airframe, torque being applied on the helicopter due to various forces. The centre of gravity affects how the pilot will have to hold the helicopter when in a stationary hover.

### Ground Effect

SFM+ simulates the torque levels of being in ground effect, IGE, and when out of ground effect, OGE. It's not the same ground effect experinced in AFM.

The probability of over-torquing is lower when IGE. The maximum torque value for IGE is reached when the helicopter is 1 rotor diameter above the ground.

## Differences between SFM+ and AFM

1. SFM+ is merely an extension of the base game SFM. It allows for a more realistic flight profile within the confines of the game engine
2. AFM  was made by BI and simulates the flight mode in a very different plane. Here wind effects, stress damage and auto-trim are simulated within the helicopter. SFM+ does not have any of these as the base game engine does not take them into account.
3. SFM+ still has the limitation of the helicopter not being able to land at high speeds as compared to AFM.
4. Contact points are very different, with SFM+ taking a geom land contact point, while AFM takes very specific points. 
5. No *****auto-rotation***** in SFM+. It is derived from SFM where the pilot will have to continously apply down collective to make the pitch of the blades flat.

