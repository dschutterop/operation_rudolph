# AI augmentation contract — v0.1

Work on a new scenario slug for variants. Read AGENTS.md, the schema, SCENARIO_FORMAT.md and the entire target scenario (including GM-only files if acting as author). Never access the private Dinner Edition.

## Input and output contract
Use TASK_TEMPLATE.md. Record requested player count, GM count, duration, language, tone, invariant IDs/facts, allowed changes and non-goals. Return changed files, ID migration table, revised clue-to-candidate table, knowledge timeline, evidence for each acceptance criterion, actual test commands and remaining human checks.

## Operations
- Expand: add named roles with meaningful duties, dossiers and fair evidence relationships. Introduce stable unused IDs. Update opening/roster, every relevant evidence narrative and candidate set, witness instructions, solution, GM guide and QA. Ensure new roles are neither automatically innocent without explanation nor additional valid culprits.
- Shrink: select removable roles, migrate every affected reference and rewrite clues and conversations. Never simply delete a dossier. Preserve the culprit unless explicitly allowed to change it. Re-check whether the solution becomes obvious prematurely.
- Shorten/extend: adjust the GM timing and activities as well as minutes. Preserve required evidence and opportunities to speak. Do not equate time budget with measured play time.
- Translate/retheme: preserve stable IDs and factual relationships, translate titles, all player and GM text and evidence. Set language to a supported locale (en/nl today). Avoid inventing historical claims. Check each clue's meaning, not only its syntax.
- Rebuild using make validate test build release SCENARIO=<slug>; inspect generated PDFs and the shared/GM ZIP contents. Perform a blind evidence-based desk solve without reading the solution, then compare. A human playtest is still mandatory for release.

## Acceptance checks
1. Exactly the requested number of roles and target minutes. Sum GM phase allocations.
2. All references resolve; unique declared solution; each evidence candidate set agrees with its actual narrative.
3. No required fact is accessible only through a culprit confession; no premature public reveal. For a three-round mystery, record candidates after each round and check whether each clue is necessary.
4. Every player has a concrete interaction and at least one informative contribution.
5. The shared pack excludes GM guide, dossiers, staged clues and solution; the public repository itself is not a secrecy boundary.
6. All tests pass; no private data; report unperformed print and human playtest.

## Example request
Make an independent eight-player, 60-minute English variant of last-telegram in a fictional alpine hotel. Keep R-02 as culprit and the three logical conditions; add two roles with meaningful testimony. Rewrite every affected file, GM timing, opening and evidence; preserve stable IDs. Deliver a candidate matrix and build reports. Do not claim completion if only YAML was edited.

## Limits
The tool validates the structured candidate intersection and file references, not semantics, fairness, language quality or spoilers inside arbitrary prose. The structural augmentation regression test uses synthetic mutations; it is not a completed playable translated or expanded variant.
