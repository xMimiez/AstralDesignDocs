# Icons

An icon pack replaces the icons Discord draws. You only need the ones you want to change; the rest stay Discord's.

```
chunky-lines/
├── manifest.toml
└── icons/
    ├── ic_mana_bell@3x.png
    ├── ic_mana_heart@3x.png
    └── ic_mana_settings@3x.png
```

```toml
id = "chunky-lines"
name = "Chunky Lines"
description = "Three thick icons to start your own pack from."
version = "0.0.1"

[[authors]]
name = "Your name"
id = "Your Discord user ID"

[aliases]
ic_mana_bell_z = "ic_mana_bell"
```

[See this example](../examples/icon-packs/chunky-lines).

## In the studio

**New addon** → **Icon pack**. Search the grid, then click an icon to pick a PNG or drop one on it. You can also drop many files at once: names that match go to the right place, and it lists those that don't. **Replaced only** shows your progress.

## The pictures

- **PNG** with a see-through background. Export SVGs to PNG first.
- **72 × 72 pixels** for `@3x`. Discord draws most icons at 24 points, and phones use three pixels a point.
- Leave a small margin so icons don't look bigger than their neighbours.

**The name matters.** It is the icon's name, then `@3x.png`: `ic_mana_bell@3x.png`. `@2x` and `@1x` also work, and astral uses the largest it finds. A file without `@3x`, `@2x` or `@1x` is never used. All names are in the [icon name list](reference/icon-names.md). They start with `ic_`, or `astral_` for astral's own logo.

**Colours.** On iPhone, icons keep the colours of your PNG, so you can make colourful ones. That also means Discord can't dim or highlight them: a white icon stays white in the Light theme. Pick colours that show on both light and dark.

## Aliases

An alias draws one icon with another you replaced, which saves copying files:

```toml
[aliases]
ic_mana_bell_z = "ic_mana_bell"
```

The left side is the icon to change, the right side the file to use. A real file for the left name wins over its alias, and an alias can't point to another alias.

## Good to know

- Start with what you see most: `ic_mana_settings`, `ic_mana_bell`, `ic_mana_reaction`, `ic_mana_microphone` and `ic_mana_image`.
- Some names have versions like `_slash`, `_outline` or `_lock`. Do the whole family, or a button changes style when you tap it.
- Discord loads pictures such as avatars, stickers and emoji another way. Icon packs don't change them.
- If some icons stay old after you apply a pack, close Discord fully and open it again.
