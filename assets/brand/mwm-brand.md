# Mistakes Were Made: brand

> The `mwm-*` files here, and the icons and `og-image.jpg` in `apps/web/public/`, are the
> Mistakes Were Made guild's artwork. **All rights reserved**; they are not covered by the repo's
> code license. The `vintage-*` files belong to the Vintage guild ([LICENSE.md](LICENSE.md)) and
> stay only until the guild name and logo are configurable.

## Files

| File | Size | Use |
|---|---|---|
| `mwm-emblem.png` | 2000×2000, transparent | Master. The goblin-eared skull sticker. Source of every icon and the bot avatar |
| `mwm-logo.png` | 2000×1125, transparent | Master. The "MISTAKES WERE MADE" wordmark with the skull |
| `mwm-logo.webp` | 1200×671, transparent | The wordmark for the website (header, hero) |
| `mwm-patch-avatar.png` | 1024×1024 | Avatar of Patch, the Discord bot. The whole emblem sits inside Discord's circular crop |
| `mwm-discord-banner.png` | 680×240 | Discord app banner. The wordmark sits right of center, clear of the avatar |
| `mwm-patch-portrait.webp` | 640×640, transparent | Patch beside the site's news ("From Patch", `VITE_BOT_ART`): the emblem, trimmed and centered |
| `mwm-hero.webp` | 1942×809 | Home hero (`VITE_HERO_ART`): The Venomous Abyss moments after a wipe, a bandaged goblin still standing as the boss looms. Subject right, dark left for the text |
| `mwm-hero-phone.webp` | 1000×1250 | The hero on phones (`VITE_HERO_ART_PHONE`), dark at the top |
| `apps/web/public/icon-32.png`, `icon-64.png` | | Tab icons: the skull alone on a dark rounded tile |
| `apps/web/public/icon-192.png`, `icon-512.png` | | The whole sticker, transparent |
| `apps/web/public/apple-touch-icon.png` | 180×180 | The sticker on the dark canvas (iOS rounds the corners) |
| `apps/web/public/og-image.jpg` | 1200×630 | Link-preview card: the wordmark on the dark canvas |

The art is a die-cut sticker: black ink, bone fill, tan shading, and a cream outline. Keep the
outline. It is what lets the black ink sit on a dark background. Don't recolor the art, add
effects to it, or crop into the wordmark.

At 32 and 64 pixels the arrows and ears turn to noise, so the tab icons crop to the skull and
let the rest run off a tile. From 180 pixels up, use the whole sticker.

## Palette

Sampled from the two masters (the most common opaque colors), then extended with the steps a
theme needs. Sampled values are marked.

| Name | Hex | Where it comes from, and use |
|---|---|---|
| bone-50 | `#FFF8E8` | Lighter than the art. Raised surfaces on the light theme |
| **bone-100** | `#FFF1D2` | Sampled: skull fill, sticker outline, letter faces. Text on dark; canvas on light |
| bone-200 | `#F1DFB8` | Sunken surfaces on the light theme |
| bone-400 | `#B5A896` | Muted bone. Secondary text on dark |
| **tan-300** | `#F3C38C` | Sampled: the bandage. Focus ring and highlights on dark |
| tan-400 | `#E0AE6E` | Between the bandage and the shading. Links and accent text on dark |
| **tan-500** | `#D19A55` | Sampled: skull shading (the wordmark's letter shading is `#C8934D`). The brand gold: buttons on dark, decoration on light |
| tan-700 | `#7A4E1C` | The arrow shafts, darkened. Gold text and buttons on light |
| **ink-975** | `#0A0A0C` | Sampled: the linework and wordmark fill. Sunken surfaces on dark |
| ink-950 | `#14110D` | The ink, warmed. Canvas on dark; the background of the avatar, banner and OG card |
| ink-900 | `#1C1813` | Text on light |
| ink-800 | `#26201A` | Raised surfaces on dark |
| ink-700 | `#3A3128` | Borders on dark |
| ink-600 | `#6B5B48` | Strong borders on dark |
| ink-500 | `#5E4F3D` | Secondary text and strong borders on light |
| red-300 | `#F0705A` | Accent, **not in the art**. Wipe red, for the Horde: danger, declined, the second accent on dark |
| red-600 | `#A62F1A` | The accent on light: links, primary buttons, danger |

The art has three colors, so the accent is a proposal. Red fits a Horde guild named after its
wipes, and it sits well beside the tan. Use it sparingly: the brand is bone, tan and black.

## Proposed theme mapping

For the two themes in `libs/design-tokens` (`vintage-dark`, `vintage-parchment`). Nothing in
`libs/design-tokens` changes yet. This waits for the per-guild theme override.

| Token role | Dark | Light ("bone") |
|---|---|---|
| `surface.canvas` | ink-950 `#14110D` | bone-100 `#FFF1D2` |
| `surface.raised` | ink-800 `#26201A` | bone-50 `#FFF8E8` |
| `surface.sunken` | ink-975 `#0A0A0C` | bone-200 `#F1DFB8` |
| `surface.inverse` | bone-100 `#FFF1D2` | ink-950 `#14110D` |
| `text.primary` | bone-100 `#FFF1D2` | ink-900 `#1C1813` |
| `text.secondary` | bone-400 `#B5A896` | ink-500 `#5E4F3D` |
| `text.inverse` | ink-900 `#1C1813` | bone-100 `#FFF1D2` |
| `text.accent` | tan-400 `#E0AE6E` | red-600 `#A62F1A` |
| `accent.primary` / `accent.contrast` | tan-500 `#D19A55` / ink-950 `#14110D` | red-600 `#A62F1A` / bone-50 `#FFF8E8` |
| `accent.secondary` / `accent.on-secondary` | red-300 `#F0705A` / ink-950 `#14110D` | tan-700 `#7A4E1C` / bone-50 `#FFF8E8` |
| `border.default` | ink-700 `#3A3128` | `#1C181333` |
| `border.strong` | ink-600 `#6B5B48` | ink-500 `#5E4F3D` |
| `focus.ring` | tan-300 `#F3C38C` | red-600 `#A62F1A` |
| `feedback.danger` | red-300 `#F0705A` | red-600 `#A62F1A` |
| `feedback.success` | `#6FCF5A` (unchanged) | `#2E6B1F` (unchanged) |
| `logo.ink` / `logo.paper` | ink-975 `#0A0A0C` / bone-100 `#FFF1D2` | the same |

`meta name="theme-color"` and the first-paint colors in `apps/web/index.html` would follow the
canvas and primary text: `#14110D` / `#FFF1D2` on dark, `#FFF1D2` / `#1C1813` on light.

On the light theme the sticker's cream outline is the canvas color, so the art sits on the page
without a visible edge. That is intended. Role, sign-up, item-quality and class colors keep
Vintage's values: they are game facts or were already tuned for contrast.

### Contrast (WCAG 2.1)

Text pairs need 4.5:1. Every pair below passes; most pass AAA (7:1).

| Theme | Text | On | Ratio |
|---|---|---|---|
| Dark | `text.primary` `#FFF1D2` | canvas `#14110D` | 16.8 |
| Dark | `text.primary` `#FFF1D2` | raised `#26201A` | 14.4 |
| Dark | `text.primary` `#FFF1D2` | sunken `#0A0A0C` | 17.7 |
| Dark | `text.secondary` `#B5A896` | canvas `#14110D` | 8.1 |
| Dark | `text.secondary` `#B5A896` | raised `#26201A` | 6.9 |
| Dark | `text.accent` `#E0AE6E` | canvas `#14110D` | 9.4 |
| Dark | `text.accent` `#E0AE6E` | raised `#26201A` | 8.0 |
| Dark | `accent.contrast` `#14110D` | `accent.primary` `#D19A55` | 7.6 |
| Dark | `accent.on-secondary` `#14110D` | `accent.secondary` `#F0705A` | 6.4 |
| Dark | `feedback.danger` `#F0705A` | canvas `#14110D` | 6.4 |
| Dark | `feedback.danger` `#F0705A` | raised `#26201A` | 5.5 |
| Dark | `feedback.success` `#6FCF5A` | raised `#26201A` | 8.2 |
| Dark | `text.inverse` `#1C1813` | inverse `#FFF1D2` | 15.8 |
| Light | `text.primary` `#1C1813` | canvas `#FFF1D2` | 15.8 |
| Light | `text.primary` `#1C1813` | raised `#FFF8E8` | 16.7 |
| Light | `text.primary` `#1C1813` | sunken `#F1DFB8` | 13.4 |
| Light | `text.secondary` `#5E4F3D` | canvas `#FFF1D2` | 7.1 |
| Light | `text.secondary` `#5E4F3D` | sunken `#F1DFB8` | 6.0 |
| Light | `text.accent` `#A62F1A` | canvas `#FFF1D2` | 6.2 |
| Light | `text.accent` `#A62F1A` | sunken `#F1DFB8` | 5.3 |
| Light | `accent.contrast` `#FFF8E8` | `accent.primary` `#A62F1A` | 6.5 |
| Light | `accent.on-secondary` `#FFF8E8` | `accent.secondary` `#7A4E1C` | 6.8 |
| Light | `feedback.success` `#2E6B1F` | canvas `#FFF1D2` | 5.8 |
| Light | `feedback.success` `#2E6B1F` | sunken `#F1DFB8` | 4.9 |
| Light | `text.inverse` `#FFF1D2` | inverse `#14110D` | 16.8 |

Two things fail as text and must stay decoration: tan-500 `#D19A55` on the light canvas (2.2),
which is why gold text on light uses tan-700 (6.4), and the dark theme's strong border
`#6B5B48` (2.9 on canvas), which is a border, not text.

## Regenerating

`tools/mwm-build.py` makes everything above from the two masters:

```sh
uv run assets/brand/tools/mwm-build.py
```

The masters were cleaned from the generator's PNGs with the same script (`--clean EMBLEM LOGO`).
Those files carried faint speckle in the "transparent" background (about 98,000 pixels of
alpha 1 to 60 noise in the emblem, 25,000 in the wordmark). Cleaning keeps the one connected
piece of art with its anti-aliased edge, zeroes everything else, and gives the edge pixels the
outline's color so nothing halos on dark. The originals are not in the repo.

## Hero art

Generated 2026-12-10 with Gemini (version 2 of 4 drafts) for Season 2's raid, The Venomous Abyss. The
brief: original art in the spirit of WoW key art, not traced from Blizzard's; Vintage's hero layout
(subject and weight right, the left ~45% dark and low-detail for the headline and buttons, the left
and bottom edges falling off to the canvas `#14110D`); the brand's bone, tan and ink with the venom
green held back so the tan buttons and wipe red still read. The goblin's bandage and arrows echo the
emblem. It was then repainted to match Vintage's hero: oil-paint brushwork with no ink outlines,
worn armor, smoke and embers, and all five of Ula'tek's heads. When the raid changes, make a new pair to the same brief and keep each under 250 kB.
