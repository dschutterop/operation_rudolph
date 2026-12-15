# Christmas Deco — visual design system

## Identity
Interwar (1920–1935) Art Deco grand-hotel Christmas mystery: mahogany, velvet, brass, winter pine, wax-seal formality, candlelight and aristocratic tension. Festive, tactile and readable rather than kitsch or horror. This is a new clean-room interpretation of the agreed visual direction, not a copy of the private Dinner Edition or its actual artwork. No existing game-brand marks.

## Tokens
| Token | Hex | Role |
|---|---|---|
| Midnight Pine | #1E342D | Primary headings and structure |
| Burgundy Velvet | #6A1F2B | Confidential/GM accents |
| Antique Gold | #B08D57 | Decorative lines and ornament only |
| Ivory Paper | #F3EBDD | Small pale areas; white paper remains default |
| Walnut Ink | #2B241F | Text |
| Neutral rule | #A69F95 | Form lines |

All semantic distinctions have text labels, not color alone. Mono uses dark gray/white and recolors the emblem. No simulated full-page paper texture or full-page ink flood.

## Typography
Body 12.5 pt Georgia / DejaVu Serif, 1.42 line height; display 24–34 pt bold serif; labels 9–11 pt DejaVu Sans. No downloaded fonts or network dependency. Proposed future Cinzel / Source Serif 4 / Source Sans 3 require a separately reviewed font bundle. Use large, sparse location cards (36 pt title). Long prose can flow to additional pages.

## Components
| Class | Purpose | Format |
|---|---|---|
| shared | Opening, cast, rules and dedicated accusation sheet | A4 |
| dossier | Named recipient and stable role ID | A4 |
| evidence | Explicit round and evidence ID; restrained ornament | A4 |
| gm | Guide / solution; explicit GM-only label | A4 |
| cover | Invitation / title-page specimen | A4 |
| form | Writable accusation layout | A4 |
| location | Large-print table card specimen | A5 landscape |

The shared accusation section starts on a new page and has labeled fields. It is not a separate ZIP entry, preserving pack compatibility. All production docs use the same local template and theme; cover and location are design specimens, not scenario canon or automatically generated scenario materials yet.

## Asset system
`assets/brand/rudolph.svg` is a newly authored geometric vector with symmetrical antlers, a small burgundy nose and gold star. Shared header and diamond rule give a consistent visual vocabulary. No third-party artwork, textures or fonts are embedded. Original creative content is CC BY 4.0; template code is MIT. Trademark rights and third-party font rights are not granted. More elaborate stationery, wax seals, invitations, menus and location-card authoring are follow-up items, not shipped as complete components.

## Build
```sh
make release SCENARIO=last-telegram PROFILE=color
make release SCENARIO=last-telegram PROFILE=mono
make design-preview PROFILE=color
make design-preview PROFILE=mono
```
Default is color. Mono outputs to a separate directory; no overwriting the color pack. Synthetic specimens in dist/design-preview are not scenario documents and must not enter player/GM ZIPs.

## Release gate
Check real PDF output in both profiles, all pages, page sizes, line breaks, readable ID/classification labels, sufficient writable space, no spoilers, grayscale distinction, home-printer margins and dim-light legibility. Physical proof and human review remain mandatory; CI is only a smoke test.
