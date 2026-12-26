---
title: JVMF
lead: The Joint Variable Message Format page, where the crew reads, answers and sends text and position messages, and the JVMF Tablet.
keywords: [jvmf, joint variable message format, messages, free text, position report, posrep, ack, wilco, haveco, cantco, jvmf tablet, ctab]
seats: [PLT, CPLT]
---

The Joint Variable Message Format (JVMF) page is a message system. Pilots read and answer messages on an MFD. Anybody with a JVMF Tablet can write messages, also on the ground. Press `B6`{: .vab} (`JVMF`{: .mpd}) on any MFD to open the page.

## Keys

| Key | Label | Function |
| --- | --- | --- |
| `L1`{: .vab} | `NEW MSG`{: .mpd} | Opens the window to write a free text message |
| `L2`{: .vab} | Up arrow | Selects the message before |
| `L3`{: .vab} | Down arrow | Selects the next message |
| `L4`{: .vab} | `SET WAYPT`{: .mpd} | Makes a waypoint from a position message |
| `L5`{: .vab} | `DEL MSG`{: .mpd} | Deletes the selected message, for you only |
| `T3`{: .vab} | `ACK`{: .mpd} | Answers "acknowledged" |
| `T4`{: .vab} | `WILCO`{: .mpd} | Answers "will comply" |
| `T5`{: .vab} | `HAVECO`{: .mpd} | Answers "have complied" |
| `T6`{: .vab} | `CANTCO`{: .mpd} | Answers "cannot comply" |
| `B4`{: .vab} | `IVHMS`{: .mpd} | Opens the [IVHMS Page]({{ '/displays/mfd/ivhms/' | relative_url }}) |
| `B1`{: .vab}–`B3`{: .vab}, `B5`{: .vab}, `B6`{: .vab} | `PFD`{: .mpd} `ND`{: .mpd} `EICAS`{: .mpd} `TAC`{: .mpd} `JVMF`{: .mpd} | The [page keys]({{ '/displays/mfd/' | relative_url }}#page-keys) |

## Indications

| Part | What It Shows |
| --- | --- |
| `RECEIVE QUEUE`{: .mpd}, on the left | The list of messages: type, sender and time. A dash marks the selected message. |
| Right side | The selected message, with `FROM`{: .mpd}, `TO`{: .mpd} and `STATUS`{: .mpd} |
| Counter | The number of the selected message and the total |

There are two types of message.

| Type | Name in the List | Content |
| --- | --- | --- |
| Free text | `FRTXT`{: .mpd} | Up to ten lines of text |
| Position | `POSRPT`{: .mpd} | `GRID`{: .mpd}, `ELEV`{: .mpd}, `NAME`{: .mpd} and `COMMENTS`{: .mpd} |

## Reading and Answering a Message

A new message shows the advisory `NEW JVMF MSG`{: .mpd} on the [EICAS]({{ '/displays/mfd/eicas/' | relative_url }}). The advisory clears when you open the JVMF page.

1. Press `B6`{: .vab} (`JVMF`{: .mpd}).
2. Select the message with `L2`{: .vab} and `L3`{: .vab}.
3. Press `ACK`{: .mpd}, `WILCO`{: .mpd}, `HAVECO`{: .mpd} or `CANTCO`{: .mpd}.
{: .steps}

Everyone who has the message sees your answer in its `STATUS`{: .mpd} line, with the time and your name. An answer to a message shows the advisory `NEW JVMF REPLY`{: .mpd}.

## Making a Waypoint From a Position Message

1. Select a position message.
2. Press `L4`{: .vab} (`SET WAYPT`{: .mpd}). A waypoint with the name of the message is added to the waypoint list.
3. Press `SET WAYPT`{: .mpd} again to make it the current waypoint.
{: .steps}

The position of the selected message is also drawn on the [TAC Map]({{ '/displays/mfd/tac/' | relative_url }}) and on the [Navigation Display]({{ '/displays/mfd/nd/' | relative_url }}). The waypoint list is described in [Points and Routes]({{ '/mission/points/' | relative_url }}).

## Writing a Message

### From the MFD

1. Press `L1`{: .vab} (`NEW MSG`{: .mpd}). The `FREETEXT`{: .mpd} window opens.
2. Fill in `TARGET`{: .mpd}. A message with an empty `TARGET`{: .mpd} is not sent.
3. Write the text. There are ten lines of 50 characters.
4. Press **Send**. **Cancel** closes the window without sending.
{: .steps}

> Every message goes to everyone with JVMF. `TARGET`{: .mpd} is only text in the `TO`{: .mpd} line. It does not limit who gets the message.
{: .warning}

### From the JVMF Tablet

The **JVMF Tablet** is an inventory item.

1. Open the ACE self-interaction menu.
2. Select **Equipment**, then **JVMF Tablet**. The `JVMF INBOX`{: .mpd} opens.
3. Select a message and press **Open** to read it, or start a new message.
{: .steps}

The tablet can write both types of message. A position message (`POSREP`{: .mpd}) has the fields `TARGET`{: .mpd}, `GRID`{: .mpd}, `ELEVATION`{: .mpd}, `NAME`{: .mpd} and `NOTES`{: .mpd}.

### Sending a Waypoint

The `SEND`{: .mpd} key on the navigation page of the [Flight Management System]({{ '/displays/fms/' | relative_url }}#navigation) sends the current waypoint as a position message.

## cTab Markers

With cTab loaded, cTab user markers come in as position messages. The message holds the details of the marker: type, size, direction of movement, position and time. See [Compatibility]({{ '/mission/compatibility/' | relative_url }}).

## Example Messages

The message list starts with two example messages: a welcome message and an example landing zone. To remove them, turn off **Enable JVMF Default Messages** in the addon options, under **Hatchet H-60 > JVMF**. See [Addon Settings]({{ '/getting-started/settings/' | relative_url }}).
