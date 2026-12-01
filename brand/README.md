# LSC Lab brand kit

The logo is a **neural leaf**: a small neural network (layers of nodes, fully connected) grown inside a leaf, ending in a red output node at the tip. The leaf stands for sustainability, the network for intelligent, large-scale distributed systems, and the red node for the lab's contribution (and the University of Amsterdam's colour).

The network is cut out of the leaf (transparent), so every logo works on any background.

## Which file to use

| Use | File |
|---|---|
| Slides on a light background | `png/lsc-logo-horizontal-2400.png` |
| Slides on a dark or coloured background, or over photos | `png/lsc-logo-horizontal-mono-white-2400.png` (or `-on-dark` for a dark background) |
| Title slide, poster, roll-up banner | `svg/lsc-logo-stacked.svg` (or `png/lsc-logo-stacked-1200.png`) |
| Slide corner / footer, small spaces | `png/lsc-mark-256.png` or `svg/lsc-mark.svg` |
| Black-and-white printing, fax-style documents | `*-mono-black.*` |
| Paper template, letterhead, thesis cover | `svg/lsc-logo-horizontal.svg` |
| Social media profile picture | `icons/icon-512.png` |
| Link preview (LinkedIn, X, Slack) | `png/social-card-1200x630.png` (already used by the website) |
| Website tab icon | `icons/favicon.svg`, `icons/favicon-32.png`, `icons/apple-touch-icon.png` (copied into `static/`) |

Prefer **SVG** wherever it is accepted (PowerPoint, Keynote, Google Slides, LaTeX via `\includesvg` or converted to PDF, Figma, Inkscape): it stays sharp at every size. Use PNG elsewhere; all PNGs have transparent backgrounds.

### Versions

- `lsc-mark`: the symbol on its own.
- `lsc-logo-horizontal`: symbol + "LSC Lab" + "Large-Scale Sustainable Computing". The default.
- `lsc-logo-stacked`: symbol above centred text.
- Colour variants: *(none)* for light backgrounds, `-on-dark` for dark backgrounds, `-mono-black` and `-mono-white` for single-colour use.

### Do

- Leave clear space around the logo of at least the height of the "L" in "LSC".
- Keep the mark at least 20 px (screen) or 6 mm (print) tall.
- Use it next to the UvA logo with equal visual weight, separated by a thin rule or generous space.

### Don't

- Recolour, stretch, rotate, outline or add shadows to the logo.
- Put the colour version on a busy photo; use `-mono-white` instead.
- Redraw the network or change the number of nodes.

## Colours

| Role | Light | Dark mode / dark backgrounds |
|---|---|---|
| Leaf green (dark half), accent | `#2E7D3E` | `#4EA65A` (logo) / `#6CC070` (site) |
| Leaf green (light half) | `#7CC47E` | `#9AD99A` |
| UvA red: output node, one accent per page | `#BC0031` | `#EF4A6A` |
| Ink (text) | `#17211B` | `#E8EDE7` |
| Ink, secondary | `#56635A` | `#A7B3AA` |
| Paper (background) | `#FFFFFF` | `#0F1712` |
| Band (light grey sections) | `#F4F5F4` | `#141E18` |
| Rules and borders | `#E3E6E3` | `#26342B` |
| Deep green band | `#12291B` | `#0A110D` |

For charts in papers and slides, a matching sequence (light to dark) is `#EEF1EE`, `#BCD9B9`, `#7CC47E`, `#2E7D3E`, with `#BC0031` to highlight the one series that matters.

## Fonts

All three are free (SIL Open Font License) and on [Google Fonts](https://fonts.google.com).

| Use | Font |
|---|---|
| Logo, headings, navigation, slide titles | **IBM Plex Sans** (SemiBold 600 for titles, Regular 400 for text) |
| Body text on the website, long-form documents | **Source Serif 4** |
| Metadata: dates, venues, labels, code, numbers in tables | **IBM Plex Mono** |

For slides: IBM Plex Sans for everything, with Plex Mono for small labels and code.

## Rebuilding the files

The SVGs are generated from one script, so the geometry and colours stay consistent. Install the Python package `fonttools`, download IBM Plex Sans (`IBMPlexSans[wdth,wght].ttf` from [google/fonts](https://github.com/google/fonts/tree/main/ofl/ibmplexsans)), then run:

```bash
python3 brand/src/build_brand.py path/to/IBMPlexSans[wdth,wght].ttf
```

This rewrites `brand/svg/` and `brand/icons/*.svg`. The PNGs are exported from those SVGs with a headless browser (Chrome) at the sizes in their file names. If you change the palette, also update the tokens at the top of `assets/css/main.css`, and regenerate `layouts/partials/mark.html` (the inline header logo) from the same script.
