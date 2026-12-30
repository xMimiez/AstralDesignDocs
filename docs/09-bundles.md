# Bundles

A bundle puts a theme, a shader and packs into one addon that people install and turn on with one switch. Every part is optional, but there must be at least one.

```
berry-night/
├── manifest.toml        the bundle itself
├── theme.toml
├── icon-pack/
│   ├── manifest.toml
│   └── icons/
├── emoji-pack/
│   ├── manifest.toml
│   ├── emoji/
│   └── animated/
├── font-pack/
│   ├── manifest.toml
│   └── fonts/
├── sound-pack/
│   ├── manifest.toml
│   └── sounds/
└── shader/
    ├── manifest.toml
    └── shader.wgsl
```

[See this example](../examples/bundles/berry-night), which has every part.

The folder names are singular and exact: `icon-pack`, not `icon-packs` or `icons`. Inside, each part looks just as it does alone.

## The one rule: same ID everywhere

The bundle's `manifest.toml`, `theme.toml` and every part's `manifest.toml` must have the **same `id`**. Each also needs a `name`.

```toml
# manifest.toml
id = "berry-night"
name = "Berry Night"
description = "A berry theme with matching icons, emoji, sounds, text and moving lights."
version = "0.0.1"

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

```toml
# sound-pack/manifest.toml
id = "berry-night"
name = "Berry Night"
volume = 0.8
```

Parts show the bundle's version, and its authors when they name none.

## What astral refuses

- A part with another ID, no name, or a manifest that doesn't parse
- A `theme.toml` without `[colors]`, or a `shader/` without `shader.wgsl`
- Any other file, including a `README.md`, a preview picture or a second theme
- File types besides `.png` icons and emoji, `.webp` moving emoji, `.ttf`, `.otf` or `.ttc` fonts, and `.mp3`, `.m4a`, `.wav`, `.caf` or `.aac` sounds
- Code: `main`, `permissions`, `activate_on` or `network_hosts` in any manifest
- The ID `discord`, and IDs starting with `custom`, `css-` or `unbound-`

Use an ID no other addon has. If someone installs, say, a sound pack with the same ID on its own, that one replaces the bundle's sounds.

Each part can be up to 16 MB, and each file up to 1 MB.

## In the studio

**New addon** → **Bundle**. Pick each part from your projects or press **New**. **Edit** opens a part in its own builder while the phone shows the whole bundle. The studio sets the IDs for you when you export or publish.

A part is still its own addon: editing it changes every bundle that uses it. A share link holds bundles up to about 700 KB; export bigger ones.

## Good to know

- To bundle several themes, make several bundles. One bundle holds one of each kind.
- A theme without `[living]` colours still matches a shader without `colors`: the shader takes the theme's gradient.
- When an update drops a part people were using, Discord's own comes back for it.
