# Astral Design Docs

How to make your own look for Discord with [astral](https://astral.llc): themes, icons, fonts, shaders, sounds, emoji and bundles.

You don't need to know how to code. The [addon studio](https://astral.llc/studio/) runs in your browser and has a builder for every kind. These pages also explain the files underneath, so you can write them by hand.

<img src="images/design-tab.png" alt="astral's Design tab with a pink theme and a Georgia font pack on" width="280">

## Start here

1. [Getting started](docs/01-getting-started.md): what everything is, and your first theme in five minutes
2. [The Design tab](docs/02-design-tab.md): what every button and switch does

## Make something

| Guide | What it changes | Hardest part |
| --- | --- | --- |
| [Themes](docs/03-themes.md) | Colours, chat background, corners, text size, single parts of the app | Finding the colour you want to replace |
| [Icons](docs/04-icons.md) | The icons Discord draws | Drawing them |
| [Fonts](docs/05-fonts.md) | The typeface of all text | Keeping each font file under 1 MB |
| [Shaders](docs/06-shaders.md) | Moving art behind your chats | A little code |
| [Sounds](docs/07-sounds.md) | Message, mute, call and voice sounds | Nothing, it's easy |
| [Emoji](docs/08-emojis.md) | Discord's standard emoji | Naming the files |
| [Bundles](docs/09-bundles.md) | All of the above, in one tap | Giving every part the same ID |

## Share it

- [Install and publish](docs/10-install-and-publish.md): theme links, your own repository, astral's marketplace
- [Troubleshooting](docs/11-troubleshooting.md)

## Look things up

- [Manifest and size limits](docs/reference/manifest-and-limits.md)
- [Colour token list](docs/reference/colour-tokens.md)
- [Icon name list](docs/reference/icon-names.md)
- [Element ID list](docs/reference/element-ids.md)

## Examples

[`examples/`](examples) is a complete repository you can copy, with one addon of each kind and a bundle of them all. Sign it with your own key before you use it, as [Install and publish](docs/10-install-and-publish.md) explains.

---

Written from astral 0.82.5's source code. astral is in beta, so things change; its own docs are at [astral.llc/docs](https://astral.llc/docs/developer/themes). This is a community guide, not an official astral page.
