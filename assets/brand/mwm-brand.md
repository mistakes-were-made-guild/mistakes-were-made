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
| venom-400 | `#8FBF4A` | Sampled: the venom pool in the hero art. Primary buttons on dark |
| venom-700 | `#3D6B1E` | The pool darkened for parchment. Primary buttons on light |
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

The art has three colors, so the accent is our choice. Red fits a Horde guild named after its
wipes, and it sits well beside the tan. Use it sparingly: the brand is bone, tan and black.

## Theme mapping

Vintage's site takes a guild's colors as data. Officers set them on the **Theme** tab in the
officers' quarters, or an agent runs the `guild-theme-set` command, which is officer only. The
colors take effect on the next page load, before the first paint. Three roles change per theme:

| Role | What it colors | Dark | Light |
|---|---|---|---|
| Accent | Primary buttons, the focus ring | venom-400 `#8FBF4A` | venom-700 `#3D6B1E` |
| Highlight | Highlighted words, links | tan-400 `#E0AE6E` | red-600 `#A62F1A` |
| Secondary | The second accent (badges, the tags beside it) | red-300 `#F0705A` | tan-700 `#7A4E1C` |

The site derives the rest:

- The button label is the canvas color or the text color, whichever reads better on both the button and its hover.
- The hover is the accent mixed 15% toward the text color.
- The focus ring follows the accent.

Buttons take the venom green of the pool in the hero art, and highlighted words stay the bandage
tan (dark) or the banner red (light), so a button never matches the title. The input, as set
on 2026-12-10:

```json
{"dark":{"accent":"#8fbf4a","highlight":"#e0ae6e","secondary":"#f0705a"},"light":{"accent":"#3d6b1e","highlight":"#a62f1a","secondary":"#7a4e1c"}}
```

`guild-theme-set` with `{}` resets to Vintage's colors.

**Surfaces and text stay Vintage's.** The site keeps its plum dark theme (canvas `#100F15`, card
`#23222C`) and its parchment light theme (canvas `#F3EAD7`, card `#FAF5EA`). The command can't
change surfaces, text, borders or the feedback colors, so the bone and ink surfaces proposed
earlier are not used. Role, sign-up, item-quality and class colors keep Vintage's values.

### Contrast (WCAG 2.1)

Every pair is measured on Vintage's surfaces, and `guild-theme-set` refuses any pair that fails.
Text needs 4.5:1; the button and focus ring against the page need 3:1 (non-text). Every pair
passes AA, and most pass AAA (7:1).

| Theme | Pair | Foreground | Background | Ratio |
|---|---|---|---|---|
| Dark | Button text on the button | `#100F15` | `#8FBF4A` | 8.83 |
| Dark | Button text on hover | `#100F15` | `#9FC762` | 9.83 |
| Dark | Button and focus ring against the page | `#8FBF4A` | `#100F15` | 8.83 |
| Dark | Highlighted words on the page | `#E0AE6E` | `#100F15` | 9.49 |
| Dark | Highlighted words on a card | `#E0AE6E` | `#23222C` | 7.82 |
| Dark | Text on the second accent | `#100F15` | `#F0705A` | 6.51 |
| Dark | Second accent as text on the page | `#F0705A` | `#100F15` | 6.51 |
| Dark | Second accent as text on a card | `#F0705A` | `#23222C` | 5.36 |
| Light | Button text on the button | `#F3EAD7` | `#3D6B1E` | 5.29 |
| Light | Button text on hover | `#F3EAD7` | `#3A601D` | 6.12 |
| Light | Button and focus ring against the page | `#3D6B1E` | `#F3EAD7` | 5.29 |
| Light | Highlighted words on the page | `#A62F1A` | `#F3EAD7` | 5.77 |
| Light | Highlighted words on a card | `#A62F1A` | `#FAF5EA` | 6.35 |
| Light | Text on the second accent | `#F3EAD7` | `#7A4E1C` | 5.99 |
| Light | Second accent as text on the page | `#7A4E1C` | `#F3EAD7` | 5.99 |
| Light | Second accent as text on a card | `#7A4E1C` | `#FAF5EA` | 6.58 |

tan-500 `#D19A55` fails as text on a light page (about 2.2:1), so the light theme uses red-600
and tan-700 instead.

**Still Vintage's colors**, tracked in vintage-guild/vintage#528:

- a few places read Vintage's teal or gold directly, such as the "3 roles" figure in the home hero, the "going" counts, poll bars and the boss ledger
- the Discord embeds
- the addon's theme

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
