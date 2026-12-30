# Getting started

## What you can make

| Word | Meaning |
| --- | --- |
| **Addon** | Anything astral can install |
| **Theme** | One text file that changes colours, backgrounds, corners and text size |
| **Pack** | A folder of pictures, fonts or sounds that replace Discord's |
| **Shader** | A small program that draws moving art behind your chats |
| **Bundle** | A theme, a shader and packs that go together |
| **Manifest** | `manifest.toml`, the file with an addon's name, version and author |
| **ID** | An addon's short name for the computer, such as `midnight-berry` |
| **Repository** | A folder on the web that astral installs addons from |

You can use one theme, one pack of each kind and one shader at a time. They mix freely: someone else's icons work with your theme.

## Three ways to make things

**On your phone.** Settings → **Design** → **Themes** → **Customize theme** changes a theme with sliders. Good for quick changes, but it only covers part of what a theme can do. See [Editing on your phone](03-themes.md#editing-on-your-phone).

**In the studio.** [astral.llc/studio](https://astral.llc/studio/) has builders for everything and a phone that redraws while you edit. Start here.

**By hand.** Everything is plain files, so any text editor works.

## Your first theme

1. Open the [studio](https://astral.llc/studio/), press **New addon** and choose **Theme**.
2. Give it a name and a one sentence description.
3. Under **Tint**, turn on **Tint Discord's greys** and pick a colour. The whole app takes on that colour.
4. Under **Colours**, press the **brand 500** chip and pick a bright colour. That is Discord's blurple: buttons, badges and switches.
5. Under **Background**, press **Add stop** twice and pick two dark colours.

Or write the same thing by hand and save it as `midnight-berry.toml`:

```toml
id = "midnight-berry"
name = "Midnight Berry"
version = "0.0.1"
description = "Deep plum backgrounds with berry pink accents."

[colors]
FF5865F2 = "FFE0559B"

[background]
gradient = ["#2B1026", "#160A1C"]

[tint]
color = "#E0559B"
saturation = 0.35

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

## Put it on your phone

A theme fits in a link. With Python 3.11 or newer on your computer:

```sh
python3 tools/theme-link.py midnight-berry.toml
```

The [script](../tools/theme-link.py) prints an `astral://theme?data=…` link. Send it to your phone, open it, and tap **Add and apply**.

Packs, shaders and bundles hold files, so they need a repository. [Install and publish](10-install-and-publish.md) shows how to make one, also without the command line.

## A minute on TOML

Manifests and themes are written in TOML:

```toml
# A line that starts with # is a note for people.
name = "Text goes in quotes"
speed = 0.8                        # numbers do not
hidden = true                      # true or false
gradient = ["#111111", "#222222"]  # a list

[background]                       # a section; what follows belongs to it
opacity = 0.5

[[authors]]                        # double brackets: you can have several
name = "First person"
id = "111111111111111111"

[[authors]]
name = "Second person"
id = "222222222222222222"
```

Put `id`, `name`, `version` and `description` at the top, above the first `[section]`. Below it they would belong to that section and astral would skip the addon.

To find your Discord user ID, turn on Developer Mode in Discord's Advanced settings, open your profile and copy your user ID. astral shows your avatar with it.

Next: [The Design tab](02-design-tab.md) or [Themes](03-themes.md).
