# Emoji

An emoji pack redraws the standard emoji, the ones every phone has. It doesn't change server emoji, and others see their own version.

```
berry-faces/
├── manifest.toml
├── emoji/
│   ├── 1f600.png
│   ├── 2728.png
│   └── 2764-fe0f.png
└── animated/
    └── 1f600.webp
```

```toml
id = "berry-faces"
name = "Berry Faces"
description = "A berry coloured grin, heart and sparkles."
version = "0.0.1"

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

[See this example](../examples/emoji-packs/berry-faces) (still pictures only).

## File names

A file is named after the emoji's code: lowercase, joined with dashes.

| Emoji | File |
| --- | --- |
| 😀 | `1f600.png` |
| ❤️ | `2764-fe0f.png` |
| 👍🏽 | `1f44d-1f3fd.png` |
| 👩‍💻 | `1f469-200d-1f4bb.png` |
| 🇫🇷 | `1f1eb-1f1f7.png` |

- `200d` glues several emoji into one and `fe0f` means "draw it in colour". Both belong in the name when the emoji has them.
- Each skin tone is its own file: `1f3fb` (lightest) to `1f3ff` (darkest).
- Emoji without a file stay Discord's.

To get a name, paste an emoji into your browser's console (F12):

```js
[..."👩‍💻"].map((part) => part.codePointAt(0).toString(16)).join("-");
```

## The pictures

**Still:** PNG, square, see-through background. 128 to 256 pixels looks sharp; astral's own packs use 256.

**Moving:** an animated WebP in `animated/` with the same code. It needs a still picture in `emoji/` too, or it's ignored. People can turn moving emoji off with **Animated Emoji** in the Design tab.

Use exactly these: `.png` for still ones and `.webp` for moving ones. A bundle refuses anything else.

## In the studio

**New addon** → **Emoji pack**. Drop a folder, a zip or single pictures. Sets such as Noto, OpenMoji, Twemoji and Fluent work as they are. It understands names like `grinning` as well as codes, picks the sharpest copy, turns SVGs into PNGs and lists what it couldn't match. Fill in **Pictures by** when the licence asks for credit.

## How they reach the phone

Emoji packs can be huge, so installing one downloads only its list. Each picture is fetched the first time Discord shows it. That means:

- The pack must stay online at the same address. If you delete the repository, emoji people haven't seen yet stop loading.
- An emoji pack only works when installed from a repository or the marketplace. Copying the folder by hand isn't enough, because astral reads the pictures' addresses from the signed list.
- Don't use Git LFS with `raw.githubusercontent.com`. It serves a small text file in place of the picture.

## Good to know

- Smileys, hearts, hands and 🔥 ✨ 🎉 😭 💀 cover most of what people send. Start there.
- Look at them small. In a chat an emoji is about as tall as a line of text.
- Check the licence of a set before you publish it. OpenMoji, for example, asks for credit.
