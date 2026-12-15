# Printing — Christmas Deco

## Choose a profile
Use `PROFILE=color` for restrained pine, burgundy and gold; `PROFILE=mono` for a grayscale laser printer. White paper is intentional: cream paper can supply the warm background without using ink. Color and mono builds use separate output directories.

## Scenario packs
Build with `make release SCENARIO=last-telegram PROFILE=color`. Unzip the shared and GM packs separately. The shared player PDF contains a dedicated accusation page: print a copy per player. Print each private dossier once for its assigned role, each evidence document once for its assigned round, and GM guide/solution once for the host. Refer to the scenario's own GM guide for quantities. Do not hand players the GM ZIP. Keep all pages of multipage documents together and label envelopes by ID.

## Printer settings
Print A4 at actual size / 100%, single-sided unless the host explicitly verifies duplex order. Keep the 17–19 mm page margins. Use ordinary 80–100 g/m² for dossiers and evidence; 160–200 g/m² optional for cover and table cards if supported by the printer. For A5 landscape samples, select A5 landscape or use a correctly configured 2-up A4 print; do not shrink body documents to A5. Check one proof page under actual dining light before bulk printing.

## Preview
`make design-preview PROFILE=color` produces synthetic cover, dossier, evidence, GM, form and A5 location specimens. They contain no real scenario evidence. The preview is not a playable pack. No scenario-driven cover, menu or location-card generation is claimed yet.

## Quality checklist
- All pages present; no clipping or missing glyphs.
- Role name, evidence round/ID, and GM-only label legible without color.
- Enough writing space on the accusation sheet.
- No private documents mixed into the shared pack.
- Physical proof and human review recorded before release.

Keep the CC BY 4.0 attribution and license URL when sharing or adapting printed game documents. Identify your changes and retain third-party notices where applicable. See ../LICENSE.md.
