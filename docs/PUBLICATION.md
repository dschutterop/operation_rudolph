# Publication and freeze checklist

## Private reference (outside this repository)
- [ ] Owner identifies the definitive Dinner Edition bundle and exact SHA-256, preserves immutable original and backs it up separately.
- [ ] Owner marks original project read-only by convention; restrict write permissions where available. No further content changes; physical print/play checks may be recorded externally.
- [ ] Do not put private hash, bundle, Git history, guest list or location details into the public tree without review.

## Community publication gate
- [ ] Owner reviews every source file, generated artifact, metadata and Git history for private material and third-party rights.
- [x] Owner approves MIT for software and CC BY 4.0 for original public narrative/design. See LICENSE.md and NOTICE.md. Private material and trademark rights excluded.
- [ ] Independently review trademark/name risks, dependencies, embedded font licenses and third-party rights before a packaged release.
- [ ] Complete physical print proof and human spoiler/logic test. Approve public disclosure of community GM sources; anyone can read them.
- [x] A fresh, public Community Edition repository exists at `dschutterop/operation_rudolph`.
- [ ] Verify CI on GitHub and protect `main` after the first successful run.
- [ ] Review the existing public commit history and author metadata. Public visibility does not imply completion of the rights or privacy review.
- [ ] Tag `v0.1.0-alpha` or a later approved release. Attach shared player ZIP and separately labeled GM ZIP to release. Do not link the GM ZIP in player-facing invitations. Mark GM download as containing solutions.

Local initialization (after review):
```sh
git init -b main
git add .
git commit -m "Initialize Community Edition alpha"
```
The original alpha package did not create a remote; the owner subsequently created and populated the public repository.
