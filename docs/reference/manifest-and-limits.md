# Manifest and size limits

## Keys for every kind

A theme has these at the top of its own file. Everything else has them in `manifest.toml`.

| Key | Needed | What it is |
| --- | --- | --- |
| `id` | Yes | Letters, numbers, `-`, `_` and `.`, up to 128. No `..`, and not `discord`. Must equal the folder name, or a theme's file name |
| `name` | Yes | What people see |
| `description` | To publish | One sentence |
| `version` | To publish | Three numbers, such as `0.0.1` |
| `[[authors]]` | To publish | `name` and `id`, the Discord user ID in quotes. One block per person |
| `platforms` | No | `["ios"]`, `["android"]` or both. Leave out for everywhere |
| `min_discord` | No | The oldest Discord version it works on, such as `"358.0"` |

`platforms` and `min_discord` decide what the marketplace offers, so repeat them in `index.toml`.

## Keys for one kind

| Kind | Keys |
| --- | --- |
| Theme | `[colors]` (required), `[background]`, `[living]`, `[radius]`, `[font]`, `[tint]`, `[tokens]`, `[glass]`, `[[elements]]` |
| Icon pack | `[aliases]` |
| Font pack | `[faces]` |
| Sound pack | `volume` |
| Shader | `colors`, `speed`, `opacity` |
| Emoji pack, bundle | None |

## Limits

| What | Limit |
| --- | --- |
| One file in a pack or bundle | 1 MB |
| A theme file | 1 MB |
| A pack | 16 MB. Emoji pictures don't count, since they load one at a time |
| A bundle | 16 MB for each part |
| `index.toml` | 512 KB |
| `shader.wgsl` | 16 KB |
| Shader colours | 4 |
| Living background colours | 3 |
| Gradient colours | 8 |
| Colour swaps | 1024 |
| Element rules | 64 |
| Theme link | 16 KB |
| Your own themes in sync and backups | 64 KB each, 256 KB together |
| Repositories on one phone | 16 |

## Rules for astral's marketplace

astral checks these on every pull request. Your own repository doesn't need them.

- The ID equals the folder name, or the theme's file name without `.toml`.
- Names are in Title Case with single spaces. Only "astral" stays lowercase.
- Descriptions start with a capital, end with a period, fit on one line and have 200 characters at most.
- `platforms`, if present, isn't empty.
- `name`, `description`, `platforms` and `min_discord` are the same in the manifest and `packages/catalog/index.toml`.
- A bundle's ID isn't used by any other addon.
- Shaders compile.
- TOML uses `[sections]`, not `{ inline = "tables" }`.
