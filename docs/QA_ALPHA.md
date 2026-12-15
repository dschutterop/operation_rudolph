# QA — 0.1.0-alpha

Local execution in the build environment:

| Check | Result |
|---|---|
| `make validate` | PASS |
| `make test` | PASS: 9 tests (baseline, 7 invalid mutations, release distribution) |
| `make build` | PASS |
| `make release` | PASS |
| PDF page count | PASS: 8 files, 1 A4 page each |
| Visual review of rendered pages | PASS: no visible clipping in overview; basic layout only |
| Shared PDF content spot check | PASS: no culprit ID, explicit solution statement or private drawer detail |
| Candidate consistency | PASS: two independent records, neither sufficient alone; their intersection matches one role |
| Physical proof / human playtest | NOT RUN |
| GitHub Actions | Configured, not run on GitHub |
| Original baseline / migration | NOT VERIFIED: original release package unavailable here; independently written sample only |
| Privacy and rights review / licensing / public push | PENDING OWNER APPROVAL |

Tests do not establish that arbitrary prose is spoiler-free, logically complete or balanced. The sample is deliberately small and is not the final community mystery dinner. Reproducible commands are supplied; bit-identical PDFs across platforms and locked transitive dependencies are not yet guaranteed.
