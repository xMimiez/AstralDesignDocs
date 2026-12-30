# Install and publish

## Which way?

| Way | Works for | People get updates |
| --- | --- | --- |
| [Theme link or picture](03-themes.md#sharing) | Themes | No |
| [Your own repository](#your-own-repository) | Everything | Yes |
| [astral's marketplace](#astrals-marketplace) | Everything | Yes, and everyone can find it |

The **Install Plugin** button on the Plugins page takes a `.zip`, but only for plugins. A theme, pack or bundle `.zip` won't work there, and there is no button that installs one from a file. For testing on your own phone, use your own repository.

## Your own repository

A repository is a folder on the web with a list of addons, signed with a key only you have. A free public GitHub repository works.

```
my-looks/
├── index.toml           the list
├── index.toml.sig       made when you sign
├── themes/
│   └── midnight-berry.toml
├── icon-packs/
│   └── chunky-lines/
├── emoji-packs/
├── font-packs/
├── sound-packs/
├── shaders/
└── bundles/
    └── berry-night/
```

### Without the command line: the studio

1. Make a public GitHub repository.
2. In the studio, sign in so your addon names you as its author. Open the addon and choose **Publish to GitHub**.
3. Change **Repository** from `astral-app/astral` to yours, such as `you/my-looks`.
4. Press **Make a signing passkey**. It's your key: lose it and everyone has to add your repository again. iCloud Keychain, Google Password Manager and most security keys can hold one.
5. Press **Open pull request**, then merge it on GitHub. The studio has signed the addon and updated `index.toml`.
6. Copy the `astral://repo/add` link from the dialog and open it on your phone.

### With the command line

Get `astral-dev`. With [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) it takes seconds on Apple silicon Macs and 64-bit Linux:

```sh
cargo binstall --git https://github.com/astral-app/astral astral-tools
```

Elsewhere, build it: `cargo install --locked --git https://github.com/astral-app/astral astral-tools --bin astral-dev`.

**1. Write `index.toml`.** One entry per addon:

```toml
[[themes]]
id = "midnight-berry"
name = "Midnight Berry"
version = "0.0.1"
description = "Deep plum backgrounds with berry pink accents."
base = "themes/midnight-berry.toml"

[[themes.authors]]
name = "Your name"
id = "Your Discord user ID"

[[bundles]]
id = "berry-night"
name = "Berry Night"
version = "0.0.1"
description = "A berry theme with matching icons, emoji, sounds, text and moving lights."
base = "bundles/berry-night/"

[[bundles.authors]]
name = "Your name"
id = "Your Discord user ID"
```

The lists are `[[themes]]`, `[[icon-packs]]`, `[[emoji-packs]]`, `[[font-packs]]`, `[[sound-packs]]`, `[[shaders]]` and `[[bundles]]`. `base` is where the addon is, starting from `index.toml`: a file for a theme, a folder ending in `/` for the rest. Add `platforms` or `min_discord` if the manifest has them.

[`examples/index.toml`](../examples/index.toml) lists one of each.

**2. Make a key**, once, outside the repository:

```sh
astral-dev keygen ~/my-astral-key
```

> [!CAUTION]
> `repo-signing.pem` is secret. Never commit or send it: whoever has it can publish as you. Keep a backup, since you can't get it back. `repo-signing.pub` is safe to share.

**3. Sign and upload:**

```sh
astral-dev sign --key ~/my-astral-key/repo-signing.pem .
git add -A
git commit -m "Update addons"
git push
```

This writes a `signature` in each folder and `index.toml.sig`. **Sign again after every change**, however small, or the install fails.

**4. Make the link:**

```sh
astral-dev link --url https://raw.githubusercontent.com/you/my-looks/HEAD/index.toml --public ~/my-astral-key/repo-signing.pub --name "My Looks"
```

### Signing with GitHub instead of a key

GitHub Actions can sign for you, so there's no key to lose. Save this as `.github/workflows/sign.yml`:

```yaml
on:
  workflow_dispatch:
permissions:
  contents: write
  id-token: write
jobs:
  sign:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: cargo-bins/cargo-binstall@main
      - run: cargo binstall -y --git https://github.com/astral-app/astral astral-tools
      - run: astral-dev sign --keyless .
      - run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add -A
          git commit -m "Sign addons"
          git push
```

Run it from the **Actions** tab after each change. Make the link with `--github you/my-looks` in place of `--public`.

### Adding it on a phone

1. Open the `astral://repo/add…` link. If an app won't let you tap it, paste it into the browser's address bar.
2. astral shows the address and a key fingerprint. Tap **Add repository**.
3. Your addons are now in the marketplace. The download button in the Design tab opens it.
4. Install, then tap **Apply** in the Design tab.

You can link straight to one addon, for people who added your repository: `astral://install/bundle/berry-night`. The middle word is `theme`, `icon-pack`, `emoji-pack`, `font-pack`, `sound-pack`, `shader` or `bundle`.

People can have 16 repositories and remove yours in Settings → **Marketplace** → **Repositories**.

### Releasing an update

1. Change the files.
2. Raise `version` in the manifest *and* in `index.toml`.
3. Sign and push.

astral looks for updates when Discord opens and at most every 6 hours after that. GitHub can also keep serving the old file for a few minutes.

If your ID is the same as one in astral's marketplace, only astral's shows. Pick another.

### Names in other languages

Put a file per language in `languages/`, such as `languages/de.toml`. Leave out what you don't want to translate:

```toml
["midnight-berry"]
name = "Mitternachtsbeere"
description = "Tiefes Pflaumenblau mit Beerenrosa."
```

Signing adds them to `index.toml`.

## astral's marketplace

Send a pull request to [astral-app/astral](https://github.com/astral-app/astral). The studio's **Publish to GitHub** does it for you when **Repository** stays `astral-app/astral`. By hand:

1. Put the addon in `packages/addons/`: `themes/<id>.toml`, or `icon-packs/<id>/`, `emoji-packs/<id>/`, `font-packs/<id>/`, `sound-packs/<id>/`, `shaders/<id>/`, `bundles/<id>/`.
2. Add its entry to `packages/catalog/index.toml`. Leave out `added` and `updated`; astral fills those in and signs it after merging.
3. Follow the [naming rules](reference/manifest-and-limits.md#rules-for-astrals-marketplace).
4. Include screenshots in the pull request.

Only send work you made or may share, and credit the artist.
