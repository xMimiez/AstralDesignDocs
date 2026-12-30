# Themes

A theme is one `.toml` file. It needs an `id`, a `name` and a `[colors]` section, which may be empty. Everything else is optional.

- [Pick the right tool](#pick-the-right-tool)
- [Colours](#colours-replace-one-colour-with-another)
- [Tint](#tint-recolour-everything-else)
- [Tokens](#tokens-replace-a-colour-by-name)
- [Background](#background)
- [Living background](#living-background)
- [Corners and text size](#corners-and-text-size)
- [Elements](#elements-single-parts-of-the-app)
- [Liquid Glass](#liquid-glass)
- [Editing on your phone](#editing-on-your-phone)
- [Importing](#importing-other-themes)
- [Sharing](#sharing)

[`every-option.toml`](../examples/themes/every-option.toml) uses all of it in one file.

## Pick the right tool

| You want to | Use |
| --- | --- |
| Give the whole app a colour | `[tint]` |
| Change one exact colour everywhere it appears | `[colors]` |
| Change one named colour, and leave others that look the same | `[tokens]` |
| Restyle or hide one button or row | `[[elements]]` |

They stack. Start with a tint, then fix what you don't like with `[colors]`.

## How colours are written

This is the most common mistake, so read it once. **Transparency goes first almost everywhere, but last in `[tokens]`.**

| Where | Form | Half see-through red |
| --- | --- | --- |
| `[colors]`, `[background]`, `[living]`, `[tint]`, `[glass]`, `[[elements]]`, shader `colors` | `RRGGBB` or `AARRGGBB`, with or without `#` | `80FF0000` |
| `[tokens]` | CSS: `#rrggbb`, `#rrggbbaa`, `rgb()`, `rgba()`, `hsl()` | `#ff000080` |

`AA` is how solid the colour is: `FF` is solid, `80` half, `00` invisible. Leave it out and the colour is solid. A colour astral can't read is ignored, and so is `00000000`; use `01000000` for an invisible one.

## Colours: replace one colour with another

Discord's colour goes on the left, yours on the right:

```toml
[colors]
FF5865F2 = "FFE0559B" # blurple becomes pink
FF96979E = "FFB08CA3" # muted text
1F97979F = "333BA3A0" # a see-through border
```

The left side must match exactly, transparency included. Good ones to start with:

| What | Dark theme | Light theme |
| --- | --- | --- |
| Buttons, badges, switches | `FF5865F2` | `FF5865F2` |
| Furthest back background | `FF121214` | `FFF3F3F4` |
| Main background | `FF1A1A1E` | `FFFBFBFB` |
| Raised background | `FF202024` | `FFFBFBFB` |
| Cards | `FF242429` | `FFFFFFFF` |
| Strong text | `FFFBFBFB` | `FF28282D` |
| Normal text | `FFEFEFF1` | `FF2E2E34` |
| Muted text | `FF96979E` | `FF6C6D76` |
| Links | `FF4D96EE` | `FF006DD4` |
| Online green | `FF23A55A` | `FF24934E` |
| Borders | `1F97979F` | `4797979F` |
| Mention highlight | `3D5865F2` | `3D5865F2` |

[All of them](reference/colour-tokens.md) are in the token list.

- When the left side is a Dark theme colour, astral does the same swap for the matching colour in Ash, Onyx and Light. Write those colours yourself to choose something different, or set light ones with `[tokens]`.
- Colours inside gradients and coloured text are swapped too.
- A theme can hold up to 1024 swaps, counting the ones astral adds.
- Don't swap pure white or black unless you mean it. Many things use them.

## Tint: recolour everything else

A tint recolours what `[colors]` doesn't mention. It keeps how light or dark each colour is, so text stays readable.

```toml
[tint]
color = "#E0559B"
saturation = 0.35 # how strong, 0 to 1. Normally 0.45
neutral = 0.3     # what counts as grey, 0 to 1. Normally 0.3
```

astral sorts every colour into a group. Vivid colours (more colourful than `neutral`) are **accents**. Of the rest, dark ones are **backgrounds** and light ones are **text**. The main tint covers backgrounds and text, never accents, so status dots and warnings keep their meaning.

Give a group its own tint when you want to:

```toml
[tint.backgrounds]
color = "#1D4B52"
saturation = 0.4

[tint.text]
color = "#CFFAF4"
saturation = 0.3

[tint.accents] # also turns red and green into this colour
color = "#3BA3A0"
```

Leave a group's `saturation` out and it uses the colour's own. The groups go by lightness, so in the Light theme "backgrounds" is mostly the dark text and "text" is mostly the pale backgrounds.

## Tokens: replace a colour by name

Discord gives its colours names, such as `TEXT_LINK`. Two names can share a colour; tokens change one of them alone.

```toml
[tokens]
TEXT_LINK = "#7be0d6" # in every Discord theme

[tokens.TEXT_MUTED] # a different one for each
dark = "#8fb5b3"
ash = "#8fb5b3"
onyx = "#7fa5a3"
light = "#4c6e6c"
```

`all` sets every theme inside a `[tokens.NAME]` section.

> [!IMPORTANT]
> Tokens do nothing on iOS 27, which blocks the change, and stay off on a Discord version astral doesn't know yet. The rest of the theme keeps working. Set the important colours with `[colors]` and `[tint]`, and use tokens for the finishing touches.

## Background

```toml
[background]
gradient = ["#2B1026", "#160A1C"]
image = "https://example.com/wallpaper.jpg"
opacity = 0.35
```

| Key | What it does |
| --- | --- |
| `gradient` | Replaces the colours of the gradients behind Discord's screens, the ones Nitro themes use. 1 to 8 colours. Only shows where Discord draws a gradient |
| `image` | A picture behind the messages of every chat. Must start with `https://` |
| `animation` | A looping [Lottie](https://lottiefiles.com) animation, an `https://` link to its `.json`. Takes the place of `image` |
| `opacity` | How strong the picture or animation is, 0 to 1. Normally 1 |

Text sits on top of the picture, so 0.2 to 0.4 usually reads best. Host it somewhere that stays up; links to Discord attachments expire.

To copy one of Discord's own Nitro gradients, see [gradient-presets.toml](https://github.com/astral-app/astral/blob/main/docs/themes/palettes/gradient-presets.toml).

## Living background

Three soft shapes that drift slowly behind your chats, over the background picture:

```toml
[living]
scene = "aurora"
colors = ["#34D399", "#22D3EE", "#A78BFA"]
speed = 0.8
opacity = 0.5
```

| Key | Values |
| --- | --- |
| `scene` | `aurora` (tall curtains), `waves` (from the bottom) or `glow` (round lights) |
| `colors` | Up to three. With fewer they repeat; leave it out for the scene's own |
| `speed` | 0.25 to 3, normally 1 |
| `opacity` | 0 to 1, normally 0.6 |

It stands still with Reduce Motion, in Low Power Mode, when the phone is warm, and 30 seconds after your last touch. A [shader](06-shaders.md) takes its place while one is on.

## Corners and text size

```toml
[radius]
scale = 1.3 # 1 is normal, 0.25 nearly square, 2 very round

[font]
scale = 1.04 # 1 is normal
```

These multiply every corner and text size in Discord. Keep text between 0.8 and 1.3, the range the phone's own editor allows, or things stop fitting. A very small number works for square corners, but exactly 0 means "not set" and gives you normal ones. astral's own cards keep their size.

## Elements: single parts of the app

Every part of Discord's screen has an ID. `[[elements]]` restyles the ones you name:

```toml
[[elements]]
id = "message.author:"
text_color = "#7BE0D6"
text_scale = 1.05

[[elements]]
id = "composer.gift"
exact = true
hidden = true
```

**Finding the ID.** In the studio's theme builder, press **Pick on the phone** and tap what you want; it writes the rule for you. The **Elements** tab lists the IDs on each screen. Common ones are in the [element ID list](reference/element-ids.md).

**Choosing what it matches**

| Key | What it does |
| --- | --- |
| `id` | Required. Matches every ID that *starts with* this. `message.content:` covers all messages |
| `exact = true` | Only this exact ID. Needed when others start the same: `composer` also matches `composer.gift` |
| `within` | Only inside an element with this ID |
| `type` | Only elements of this kind, as the studio names them |

**Choosing how it looks**

| Key | Values |
| --- | --- |
| `background`, `text_color`, `border_color` | A colour, transparency first |
| `border_width` | 0 to 8, normally 1. Needs `border_color` |
| `radius` | 0 to 64 |
| `opacity` | 0 to 1 |
| `text_scale` | 0.5 to 3 |
| `padding` (inside), `margin` (outside) | One number, or four like `[0, 4, 0, 0]`. −64 to 64 |
| `hidden` | `true` removes it from view |
| `glass` | `true` makes it Liquid Glass on iOS 26 and newer. `background` tints it, and is a plain colour elsewhere |

A number outside its range is ignored. A theme can have 64 rules. If two rules match the same element, both apply and the later one wins where they disagree. The user's own changes and plugins win over the theme.

Don't hide things people need, such as the message box or the back button.

## Liquid Glass

```toml
[glass]
style = "clear"    # or "regular", which is easier to read on
tint = "#403BA3A0"
```

Draws the tab bar, voice controls and sheets with Apple's glass on iOS 26 and newer. Without this section, the theme follows the **Liquid Glass** switch. Android, older iPhones and phones with Reduce Transparency on keep Discord's look. Use a mostly see-through tint.

## Editing on your phone

Design → Themes → **Customize theme**:

| Section | What's there |
| --- | --- |
| **Colors** | **Tint color** and **Tint strength** |
| **Shape and text** | **Corner roundness** (0 to 2) and **Text size** (0.8 to 1.3) |
| **Chat background** | **Image URL**, **Lottie animation URL**, **Background opacity**, and **Choose photo** |
| **Tint colors from your photo** | Up to four colours taken from the photo you chose |
| **Clear** | Puts one setting back to normal |
| **Living background** | None, Aurora, Waves or Glow |
| **Your themes** | Rename, **Save as a new theme**, share, delete, and switch between your own |

Changing a theme you installed saves a copy, so the original stays as it was. A photo you choose stays on that phone: links, sync and backups leave it out. Use an `https://` picture if you want to share the theme.

Your own themes are in backups and sync, up to 64 KB each and 256 KB together. Their IDs start with `custom`, `css-` or `unbound-`, so don't use those for a theme you publish.

## Importing other themes

**Import Theme** takes these files:

| File | What carries over |
| --- | --- |
| Unbound `.json` | `raw` and `semantic` colours, and the background picture with its opacity |
| Vencord or BetterDiscord `.css` | Colour variables like `--background-primary: #111`. Light and dark versions both work |
| A theme picture (`.png`, `.jpg`, `.webp`) | The whole theme |

It does **not** take astral's own `.toml`. Use a [theme link](#sharing) for that.

For CSS, only `--variables` that hold a colour are used; `var()`, hex, `rgb()` and `hsl()` all work. Layout, fonts and pictures are left behind, because the phone app isn't a web page. A `.css` that only has an `@import` line is refused: open the address in that line, save that file and import it instead.

A small Unbound theme, where a pair means dark then light:

```json
{
	"name": "Tiny",
	"semantic": { "TEXT_LINK": ["#7be0d6", "#1d7f78"] },
	"raw": { "BRAND_500": "#3ba3a0" },
	"background": { "url": "https://example.com/wallpaper.jpg", "opacity": 0.3 }
}
```

## Sharing

- **A link.** **Your themes** → **Share theme** on the phone, or [`tools/theme-link.py`](../tools/theme-link.py) for a `.toml` file. Whoever opens it sees every address the theme loads from, then **Add and apply**. Links hold up to 16 KB.
- **A picture.** **Share Picture** makes `astral-theme.png` with the theme inside. Send it in a chat; people with astral hold it and choose **Add Theme**. Smaller themes also get a QR code, so even a re-saved copy works.
- **A repository or the marketplace.** People get updates this way. See [Install and publish](10-install-and-publish.md).

A link or picture leaves out the ID, version and authors.

## Before you share

- Look at a chat, the server list, settings, a profile and a sheet.
- Try Discord's Light theme too, or say in the description that it's for dark.
- Check that muted text is readable. The studio's **Crawl screens** lists text with too little contrast.
