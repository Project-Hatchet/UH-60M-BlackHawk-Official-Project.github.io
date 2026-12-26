---
title: IVHMS Page
lead: The Integrated Vehicle Health Management System page shows version and mod information that helps when you report a bug.
keywords: [ivhms, integrated vehicle health management system, bug report, version, debug information, mod list, modules]
seats: [PLT, CPLT]
---

The Integrated Vehicle Health Management System (IVHMS) page shows information about the aircraft, the game and the loaded mods. Take a screenshot of it when you report a bug.

> The real system records the health of the aircraft. That is not implemented yet in 0.8.0: the page is a version and mod report only.
{: .note}

## Opening the Page

| Way | Who |
| --- | --- |
| Press `B4`{: .vab} (`IVHMS`{: .mpd}) on the EICAS, ND, JVMF or CCFS page | Pilot or copilot |
| Use **Open IVHMS** in the action menu (scroll wheel) | Pilot only |

The action menu works even when you cannot click the cockpit.

When you open the IVHMS:

- all four MFDs show the page,
- the NO.1 BATT switch is set to ON.

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `T4`{: .vab} | `NUMS`{: .mpd} | Closes the IVHMS |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | Closes the IVHMS and opens that page on this screen |

`MAIN`{: .mpd}, `MAINT`{: .mpd}, `ADMIN`{: .mpd}, `END OF OP`{: .mpd}, `DATA RECVRY`{: .mpd}, `RTN`{: .mpd}, `TOGGLE`{: .mpd} and `ADMIN LOGIN`{: .mpd} are not simulated.

## Indications

| Item | Meaning |
| --- | --- |
| `FRAMEWORK STATUS`{: .mpd} | `ACTIVE`{: .mpd} when the cockpit framework of the mod runs for your seat, `NOT LOADED`{: .mpd} when it does not |
| `AIRCRAFT`{: .mpd} | `RUNNING`{: .mpd} when the engine is on, `OFF`{: .mpd} when it is not |
| Aircraft name | The name and the classname of the aircraft |
| `AIRCRAFT VERSION`{: .mpd} | The version of the Hatchet H-60 mod |
| `DATE`{: .mpd} | Your system date and time (UTC) |
| Game information | Game version, build number, branch and operating system |
| `ACE`{: .mpd}, `CBA`{: .mpd} | The versions of ACE and CBA |
| `VEHICLE MODULES`{: .mpd} | The modules of the mod for this aircraft. `ACT`{: .mpd} means the module runs, `STB`{: .mpd} means it is on standby. |
| Mod list | The mods that are loaded, with shortened names |

## Closing the Page

Press `T4`{: .vab} (`NUMS`{: .mpd}), or press any page key on the bottom row.

The screens return to the pages they show at start: PFD on MFD 1 and MFD 4, EICAS on MFD 2 and MFD 3. If you closed the IVHMS with a page key, that screen shows the page you selected.

For how to report a bug, see [FAQ and Troubleshooting]({{ '/getting-started/faq/' | relative_url }}).
