# Troubleshooting

## Installing

| Problem | Likely cause |
| --- | --- |
| A shader never appears after **Install** | A bug in astral 0.82.5 and 0.82.6. Put the shader in a [bundle](09-bundles.md) |
| The install fails | A file changed after signing. Sign again and push everything, `signature` files included |
| "Package download exceeds the size limit", or one file fails | A file over 1 MB or a pack over 16 MB |
| "Pack does not match the catalog" | The `id` in the manifest and in `index.toml` differ |
| "Theme does not match the catalog" | The same, or the theme has no `[colors]` |
| "A bundle cannot hold …" | A file that doesn't belong, often a `README.md` |
| Your repository can't be added | The address must start with `https://` and end with `.toml` |
| Your repository shows no addons | `index.toml` changed after signing, or isn't public. Open its address in a private browser window |
| One addon is missing from the list | Its ID is already used in astral's marketplace, it has no `base`, or `platforms` or `min_discord` leaves this phone out |
| The old version still installs | Raise the version in both places, then wait a few minutes for GitHub |
| A `.zip` won't install | That button is only for plugins. See [Install and publish](10-install-and-publish.md) |

## Themes

| Problem | Likely cause |
| --- | --- |
| The theme isn't listed | `id`, `name` or `[colors]` is missing, `id` is below a `[section]`, or the TOML has a mistake |
| A colour doesn't change | The left side must match exactly, transparency included. Look it up in the [token list](reference/colour-tokens.md) |
| A colour is wrong or see-through | Transparency goes first (`80FF0000`), but last in `[tokens]` (`#ff000080`) |
| `[tokens]` does nothing | iOS 27, or a Discord version astral doesn't know yet. Use `[colors]` |
| More changed than you wanted | Several things share that colour. Use `[tokens]` or `[[elements]]` |
| The background picture doesn't show | It needs a direct `https://` link to the picture, not to a page with it |
| The gradient doesn't show | It only replaces gradients Discord already draws. Use `image` or `[living]` for chats |
| An element rule does nothing | Check the ID with **Pick on the phone**, and that numbers are in range |
| A rule changes too much | IDs match by their start. Add `exact = true` |
| Glass doesn't show | It needs iOS 26 or newer and Reduce Transparency off |
| The theme changes by itself | **Day and Night Themes** is on |

## Packs and shaders

| Problem | Likely cause |
| --- | --- |
| An icon doesn't change | The file name needs the exact icon name and `@3x.png` |
| Some icons or text stay old | Close Discord fully and open it again |
| A font does nothing on Android | Fonts built into iOS don't exist there. Include a file |
| Bold text isn't bold | Fill `semibold` and `bold` too |
| A sound doesn't play | Check the name, and that the extension is lowercase. A plugin may be silencing it |
| An emoji doesn't change | Check the code, `fe0f` and `200d` included, and that the pack is still online |
| Moving emoji stand still | Each needs a still picture too, and **Animated Emoji** must be on |
| A shader shows nothing | An error in the code: open it in the studio, which marks the line. Or its alpha or `opacity` is too low |
| A shader or living background stands still | Reduce Motion, Low Power Mode, a warm phone, or no touch for 30 seconds |

## If Discord becomes unreadable

Close Discord, hold its icon on the home screen and choose **Start Without Plugins** if you can't get to Settings. On Android, holding volume down while it opens does the same. Then open Design → Themes and apply **Discord**. Safe mode also turns off **Your Changes**, but a theme stays until you switch it.

Still stuck? Ask in [astral's Discord server](https://discord.astral.llc).
