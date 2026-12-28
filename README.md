# neforgeso – brand kit

Every falkOSS project has its own name, logo, colours and look; falkOSS appears only as publisher.

## The design

- **Mark – a tree whose crown is a cloud.** Knowledge kept in many places, but rooted. The trunk is three book spines: the
  outer ones become branches and roots, the blue one in the middle is the stem of the forget-me-not in the crown
  (Esperanto *neforgesumino*). A ring joins four small ones: the people who keep the copies. The gaps are real, so any
  background shows through.
- **Five petals, five flowers** – a nod to every work being kept in several places; not a technical promise.
- **Small mark (16–48 px):** no ring, no labels on the books, a larger flower – also the favicon.
- **Colours:** night `#0D1117`, paper `#E6EDF3` for trunk and text, cloud `#CBD8F7` for the crown and forget-me-not blue
  `#6F88FF` as the one accent; yellow `#FFD84D` only as the eye of a flower. On light grounds trunk and text are ink
  `#14202B`, the crown `#C3D0F2`, the accent `#4F68E8` and the eye `#FFC61A`.
- **Wordmark:** Vollkorn Bold (`fonts/`, SIL OFL 1.1) as outlines, always lowercase, with a small forget-me-not in both
  o's. Below about 200 px width: the small lockup, without flowers in the name.
- **Claim:** The library that does not forget.

Everything here is generated: edit `generate.py` (the drawing) – `brandkit.py` (the export) stays as it is – then run
`python3 generate.py` (needs `rsvg-convert` from Homebrew `librsvg` and `uharfbuzz`: `pip install uharfbuzz`). It writes
`svg/`, `png/` and `web/`.

| Use | File |
|---|---|
| GitHub organisation avatar | `png/social/github-avatar-500.png` |
| GitHub social preview, link previews | `png/social/neforgeso-social-1280x640.png` |
| Website head (copy to the website) | `web/` – favicon.svg (follows light/dark), favicon.ico, apple-touch-icon.png, icon-192/512.png, social.png, site.webmanifest |
| Headers, documents, profile | `svg/neforgeso-lockup-on-dark.svg`, `-on-light.svg` (PNG: `png/lockup/`) |
| Small headers (below about 200 px) | `svg/neforgeso-lockup-small-on-dark.svg`, `-on-light.svg` |
| Wordmark alone | `svg/neforgeso-wordmark-on-dark.svg`, `-on-light.svg` |
| Mark alone (transparent) | `svg/neforgeso-mark-on-dark.svg`, `-on-light.svg`; one colour: `-black.svg`, `-white.svg` |
| App-like icon | `png/icon/` (rounded), `png/icon-square/` (edge to edge), `png/icon-small/` (16–48 px) |

## Where it is used

This repository is the brand's one source; the others carry copies of what they show and are updated by copying,
never edited there:

| Repository | Copies |
|---|---|
| `neforgeso/website` | `web/`, the small lockup and the mark on dark (`assets/`) |
| `neforgeso/.github` | the lockups in the organisation profile |
| `neforgeso/whitepaper` | the small lockup on light in `template/assets/` |
| `neforgeso/neforgeso` | `web/favicon.*` and the small lockup on dark in `docs/assets/`; `web/favicon.svg` in the web app's `web/public/` (if there is one) |

## Rules

- One accent; no glow, neon or gradients.
- The mark is never redrawn, recoloured or tilted; below 48 px use the small mark.
- The name is always lowercase. Fonts are never loaded from a font service.

## Licences and rights

| Files | Licence |
|---|---|
| `generate.py`, `brandkit.py`, this README | [MIT](LICENSES/MIT.txt) |
| the artwork: `svg/`, `png/`, `web/` | [CC BY-ND 4.0](LICENSES/CC-BY-ND-4.0.txt) |
| the font: `fonts/` | [SIL OFL 1.1](LICENSES/OFL-1.1.txt) |

The artwork may be copied and passed on – also in apps distributed through app stores and in other software – as it
is and naming falkOSS; changed versions may not be passed on. The licence covers the artwork's copyright, not the
name: neforgeso's name and brand belong to falkOSS – Falcon Lake Open Source Software gUG (haftungsbeschränkt) i. G., the publisher of neforgeso. They may be used to refer to neforgeso,
not for other products or in a way that suggests endorsement. **OPEN**: trademark search and registration, and a
review of these terms by someone who knows the law.
