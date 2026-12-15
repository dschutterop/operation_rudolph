# Publication and freeze checklist

## Private reference (outside this repository)
- [ ] Owner identifies the definitive Dinner Edition bundle and exact SHA-256, preserves immutable original and backs it up separately.
- [ ] Owner marks original project read-only by convention; restrict write permissions where available. No further content changes; physical print/play checks may be recorded externally.
- [ ] Do not put private hash, bundle, Git history, guest list or location details into the public tree without review.

## Community publication gate
- [ ] Owner reviews every source file, generated artifact, metadata and Git history for private material and third-party rights.
- [ ] Owner approves licensing. Proposed split: MIT for code and CC BY 4.0 for original narrative/design; separate asset/font rights. Not in force until owner approval and correct notices are added. Check name and trademark risks independently; do not imply affiliation with existing mystery game brands.
- [ ] Complete physical print proof and human spoiler/logic test. Approve public disclosure of community GM sources; anyone can read them.
- [ ] Create a fresh private GitHub repository named `operation-rudolph-public` (not a fork); import only reviewed files. Review Actions output. Switch visibility only after owner authorizes.
- [ ] Tag `v0.1.0-alpha` or a later approved release. Attach shared player ZIP and separately labeled GM ZIP to release. Do not link the GM ZIP in player-facing invitations. Mark GM download as containing solutions.

Local initialization (after review):
```sh
git init -b main
git add .
git commit -m "Initialize Community Edition alpha"
```
No remote has been created or pushed by this package.
