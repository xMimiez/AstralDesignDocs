# The Design tab

Open Settings → **Design**. The link `astral://settings/design` goes there too.

## Every page

- **Search design** filters the page by name.
- The **download button** next to it opens the marketplace for the kind you are looking at.
- The chips switch between **Themes**, **Icons**, **Emoji**, **Fonts**, **Sounds**, **Shaders** and **Bundles**.
- Each card has **Apply**, or **Applied** when it's on. The first card, **Discord**, puts Discord's own back.
- **•••** uninstalls an addon. If you were using it, Discord's own comes back. With sync on, it also goes from your other devices.
- A **Part of** label means the item came inside a bundle. You can use it alone.

## Themes

| Row | What it does |
| --- | --- |
| **Customize theme** | Edits the theme you are using. See [Editing on your phone](03-themes.md#editing-on-your-phone) |
| **Import Theme** | Reads an Unbound `.json`, a Vencord or BetterDiscord `.css`, or a theme picture. See [Importing](03-themes.md#importing-other-themes) |
| **Day and Night Themes** | Remembers one theme for day (7:00 to 19:00) and one for night, and switches by itself |
| **Follow Light and Dark Mode** | With the row above on: the day theme in light mode, the night theme in dark mode |
| **Follow Sunrise and Sunset** | With day and night on: switches at sunrise and sunset in your time zone instead of 7:00 and 19:00. It goes by the time zone's main place, not your location |
| **Liquid Glass** | Apple's glass on the tab bar, voice controls and sheets. Only shows on phones that have it (iOS 26 and newer) |
| **Your Changes** | Changes single parts of Discord without an addon |

To set up day and night: turn it on, pick a theme during the day, then pick another at night. Each time of day keeps the last theme you picked in it. If both follow switches are on, light and dark mode wins.

### Your Changes

Hides, fades, resizes or recolours one part of Discord. Your changes win over the theme, each has its own switch, and they sync. Safe mode turns them all off.

You can change usernames, message text, timestamps, reactions, the add reaction button, avatars, the gift, voice message, call, video and add server buttons, channels, categories, Server Boosts, direct messages and the Quest banner.

- **Hide**, except for things you couldn't use Discord without: usernames, messages, channels, categories and direct messages
- **Fade** to 45% strength
- **Smaller** (0.85×), **bigger** (1.25×) and **much bigger** (1.6×), for parts with text
- **Text colour** (parts with text) and **background colour**: red, orange, yellow, green, blue, purple, pink, white or gray

You can copy a change as text, such as `astral-tweak:gift_button:hide`, and someone else can paste it on the same page. On iPhones with Apple Intelligence you can also describe the change in your own words. For full control, use [`[[elements]]`](03-themes.md#elements-single-parts-of-the-app) in a theme.

## Emoji

**Animated Emoji** uses a pack's moving emoji where it has them. It's on by default; turn it off to see still ones.

## Bundles

A bundle's switch uses everything in it and leaves other kinds alone. Turning it off puts Discord's own back for the parts it changed. **•••** shows its parts, which are in use, and **Uninstall**.

## Related settings outside this tab

- **App Icon**, in astral's settings, changes the home screen icon to one of astral's. On Android it needs the patched app and Android 8 or newer.
- **Add an icon with your own picture** adds a second home screen icon that opens Discord. On iPhone you install a small profile; on Android your launcher asks first. Neither is something an addon can include.
- **Share setup**, in the marketplace, makes a QR code and link with everything you have installed.
