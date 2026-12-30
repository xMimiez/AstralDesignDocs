# Fonts

A font pack changes the typeface of Discord's text. It has 15 slots, called faces. Fill the ones you want.

```toml
id = "story-book"
name = "Story Book"
description = "Georgia for reading and Menlo for code, both built into iOS."
version = "0.0.1"
platforms = ["ios"]

[faces]
normal = "Georgia"
semibold = "Georgia-Bold"
bold = "Georgia-Bold"
normal_italic = "Georgia-Italic"
code = "Menlo-Regular"
heading = "Georgia-Bold"

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

[See this example](../examples/font-packs/story-book).

## Two kinds of font

**Your own file** works on iPhone and Android. Put a `.ttf`, `.otf` or `.ttc` in `fonts/` and write its file name:

```
my-font/
├── manifest.toml
└── fonts/
    ├── MyFont-Regular.ttf
    └── MyFont-Bold.ttf
```

```toml
[faces]
normal = "MyFont-Regular.ttf"
bold = "MyFont-Bold.ttf"
```

**A font built into iOS** needs no file, only its PostScript name, such as `AvenirNext-DemiBold`. It does nothing on Android, so add `platforms = ["ios"]`. Some that iOS has:

- Avenir Next: `AvenirNext-Regular`, `-Medium`, `-DemiBold`, `-Bold`, `-Heavy`, `-Italic`, `-BoldItalic`
- Helvetica Neue: `HelveticaNeue`, `HelveticaNeue-Medium`, `HelveticaNeue-Bold`
- Georgia: `Georgia`, `Georgia-Bold`, `Georgia-Italic`, `Georgia-BoldItalic`
- Futura: `Futura-Medium`, `Futura-Bold`
- Gill Sans: `GillSans`, `GillSans-SemiBold`, `GillSans-Bold`
- Optima: `Optima-Regular`, `Optima-Bold`
- Rockwell: `Rockwell-Regular`, `Rockwell-Bold`
- Didot: `Didot`, `Didot-Bold`
- Chalkboard: `ChalkboardSE-Regular`, `ChalkboardSE-Bold`
- American Typewriter: `AmericanTypewriter`, `AmericanTypewriter-Bold`
- For code: `Menlo-Regular`, `Menlo-Bold`, `CourierNewPSMT`, `CourierNewPS-BoldMT`

## Every face

| Face | Used for | If you leave it out |
| --- | --- | --- |
| `normal` | Messages and most text | Discord's font |
| `medium`, `semibold`, `bold`, `extrabold` | Heavier text: names, buttons, titles | `normal` |
| `normal_italic` | Leaning text | `normal` |
| `medium_italic`, `semibold_italic`, `bold_italic`, `extrabold_italic` | Heavier leaning text | The same weight upright, then `normal_italic`, then `normal` |
| `code` | Code in messages | Discord's code font |
| `code_semibold`, `code_bold` | Heavier code | `code` |
| `heading` | Discord's big display titles | Discord's heading font |
| `heading_italic` | Leaning display titles | `heading` |

If you fill only `normal`, all ordinary text uses it and nothing looks bold. Fill at least `normal`, `semibold` and `bold`. Text faces never replace code or headings.

Use a font for `code` whose letters are all equally wide, or columns won't line up.

## Keep each file under 1 MB

astral refuses any single file larger than 1 MB, and a pack larger than 16 MB. Many fonts are bigger because they hold thousands of characters. You can keep only what you need with [fontTools](https://fonttools.readthedocs.io):

```sh
pip install fonttools
pyftsubset MyFont-Regular.ttf --unicodes="U+0000-024F,U+2000-206F,U+20A0-20CF" --layout-features="*" --output-file=MyFont-Small.ttf
```

That keeps Latin letters, punctuation and currency signs. Add ranges for other languages, such as `U+0400-04FF` for Cyrillic. The phone draws missing characters with another font.

A variable font counts as one face here, so export one file for each weight.

## Good to know

- Close Discord fully and open it again after you change fonts. Text already on screen can keep the old one.
- Fonts have licences. Only publish ones that allow it; those from [Google Fonts](https://fonts.google.com) do.
- To change only the text size, use [`[font] scale`](03-themes.md#corners-and-text-size) in a theme.
- Display name styles people buy from Discord are separate fonts and stay as they are.
