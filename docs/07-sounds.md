# Sounds

A sound pack replaces the sounds Discord plays.

```
two-notes/
├── manifest.toml
└── sounds/
    ├── message1.wav
    ├── mute.wav
    └── unmute.wav
```

```toml
id = "two-notes"
name = "Two Notes"
description = "Short two note beeps for messages, mute, deafen and voice joins."
version = "0.0.1"
volume = 0.8

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

[See this example](../examples/sound-packs/two-notes).

`volume` goes from 0 to 1 and covers the whole pack. Without it, or outside that range, it's 1.

## File names

Name each file after the sound it replaces:

| File name | When it plays |
| --- | --- |
| `message1` | New message |
| `mute`, `unmute` | You mute or unmute |
| `deafen`, `undeafen` | You deafen or undeafen |
| `ptt_start`, `ptt_stop` | Push to talk on and off |
| `user_join`, `user_leave` | Someone joins or leaves your voice channel |
| `user_moved` | Someone is moved to another channel |
| `disconnect` | You leave or lose the call |
| `stream_started`, `stream_ended` | A stream starts or ends |
| `call_ringing` | Incoming call |

These are the ones astral lists. It looks up *any* sound Discord plays by its name, so a file named after one not listed here works too. Sounds you leave out stay Discord's.

## File types

`mp3`, `m4a`, `wav`, `caf` and `aac`, in lowercase. If a sound has several, astral takes the first in that order. `m4a` and `mp3` are small; `wav` is fine for short beeps. Each file can be up to 1 MB and a pack up to 16 MB.

## In the studio

**New addon** → **Sound pack**. Upload files, or make your own:

- **Make sounds**: choose a voice and tune, or press **Surprise me**, then shape it with **Pitch**, **Length**, **Brightness**, **Echo** and **Slide**. Every Discord sound gets its own version. Files you uploaded stay.
- **Record** takes a click or your voice from the microphone and cuts the silence around it.
- **Cut** trims a sound you already have.
- **Make them equally loud** evens out the whole pack.

Recorded and cut sounds can be 10 seconds long, the ringtone 30.

## Good to know

- Keep them short: under half a second for mute and push to talk, under one for messages. You hear them a lot.
- Make pairs match. Going up for `unmute` and down for `mute` tells them apart without looking.
- Trim silence at the start, or the sound feels late.
- These are sounds inside Discord. The sound of a notification while Discord is closed belongs to the phone's system.
- A plugin that silences a sound also silences your version.
- Don't publish music or game sounds you don't have the rights to.
