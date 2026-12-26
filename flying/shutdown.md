---
title: Shutdown
lead: "Shut the engines down on APU power, stop the rotor with the rotor brake and leave the aircraft ready for the next start."
keywords: [shutdown, APU, rotor brake, accumulator, power control lever, PCL, parking brake, engines off, batteries]
seats: [PLT, CPLT]
---

This shutdown keeps electrical power on with the APU while the rotor stops. It also leaves the APU accumulator full, so the next crew can start the APU.

Either pilot can work every switch on this page. In the procedures, **bold** text is a switch, lever or switch position. Text like `APU ON`{: .mpd} is a caution or advisory on the EICAS.

Keep the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}) page up. As the rotor slows, the same cautions return that you saw before the start: `GEN 1 FAIL`{: .mpd}, `GEN 2 FAIL`{: .mpd}, `HYD PUMP 1 FAIL`{: .mpd}, `HYD PUMP 2 FAIL`{: .mpd} and the servo cautions. They are normal with the rotor stopped.

## After Landing

1. Lock the tail wheel.
2. Set the parking brake.

   The `PARKING BRAKE ON`{: .mpd} advisory shows.
{: .steps}

## Aircraft Shutdown

1. Set **Fuel Pump** to **APU BOOST**.

   `PRIME BST PUMP ON`{: .mpd} shows.

2. Set **APU CONT** to **ON**.

   After about 5 seconds `APU ON`{: .mpd} shows. `APU ACCUM LOW`{: .mpd} shows too, because the start used the accumulator's charge.

3. Set **APU GEN** to **ON**.

   `APU GEN ON`{: .mpd} shows.

4. Set **NO.1 ENG PCL** and **NO.2 ENG PCL** to **OFF**.

   Both engines stop. Ng and TGT fall, and the rotor slows down.

5. Set **NO.1 FUEL SYS** and **NO.2 FUEL SYS** to **OFF**.

6. Set **Engine Ignition** to **OFF**.

7. When Nr is below 50%, set the **Rotor Brake** to **ON**.

   `ROTOR BRAKE ON`{: .mpd} shows and the rotor comes to a stop. Set it back to **OFF** once the rotor has stopped, so the next start is not blocked.

8. Wait for `APU ACCUM LOW`{: .mpd} to go out.

   The backup pump refills the accumulator in about 90 seconds. `BACK UP PUMP ON`{: .mpd} shows while it runs. When the accumulator is full, the pump stops and both advisories go out.

9. Set **APU GEN** to **OFF**, then **APU CONT** to **OFF**.

   `APU GEN ON`{: .mpd} and `APU ON`{: .mpd} go out.

10. Set **Fuel Pump** to **OFF** and **AIR SCE** to **OFF**.

    `PRIME BST PUMP ON`{: .mpd} goes out.

11. Set **STBY INST** to **OFF**, and **NO.1 GEN** and **NO.2 GEN** to **OFF**.

12. Set **NO.1 BATT** and **NO.2 BATT** to **OFF**.
{: .steps}

> Do not switch the APU off while `APU ACCUM LOW`{: .mpd} shows. The backup pump needs AC power, and with the rotor stopped the APU generator is the only source. An accumulator left low cannot start the APU again; someone then has to refill it with the hand pump. See [APU Accumulator]({{ '/flying/startup/' | relative_url }}#apu-accumulator).
{: .warning}

## Rotor Brake {#rotor-brake}

<img src="{{ '/images/uh60m/guides-engine-startup-rotor-brake-auto-start-and-cold-start-panel-485b7c7b8c.png' | relative_url }}" alt="The rotor brake lever above the upper console">

The **Rotor Brake** lever sits above the upper console. It has two positions, **OFF** and **ON**. The `ROTOR BRAKE ON`{: .mpd} advisory shows on the EICAS while it is on.

- Below 50% Nr, the brake slows the rotor to a stop. From 50% this takes up to about 23 seconds.
- Above 50% Nr, the brake does nothing. The lever moves and the advisory shows, but the rotor is not slowed.
- With the brake **ON**, an **ENG PCL** does not go to **FLY**. Set the brake **OFF** first.

Use the brake after shutdown to stop the rotor, then set it **OFF** again.

## Quick Shutdown Without the APU {#quick-shutdown}

You can skip the APU.

1. Set both **ENG PCL** levers to **OFF**.
2. Set both **FUEL SYS** levers to **OFF**.
3. Set **Engine Ignition** to **OFF**.
4. Set **NO.1 GEN** and **NO.2 GEN** to **OFF**.
5. Set **NO.1 BATT** and **NO.2 BATT** to **OFF**.
{: .steps}

The main generators drop off line when the rotor falls below 85% Nr. From then on the aircraft is on battery power only. The accumulator is not used, so it stays as full as it was.

## Waiting on the Ground

To wait on the ground with the rotor turning, leave the engines at **FLY** with the parking brake set. The generators and hydraulic pumps stay on line.

With the levers at **IDLE** the engines keep running at about 68% Ng. To go back to flight, set either lever to **FLY**; the other follows.
