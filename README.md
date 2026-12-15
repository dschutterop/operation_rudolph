# Operation Rudolph — Community Edition

**Version 0.3.0-alpha · public development preview · MIT / CC BY 4.0**

An AI-augmentable, offline-first mystery dinner framework. A game master hosts a physical investigation; players use printed roles, evidence and accusation forms. AI is useful at authoring time, never required at play time.

This is a clean-room community development branch inspired by the mechanics of the private Dinner Edition, not a Git fork of its source history. The private plot, identities of guests, original assets and solution are deliberately absent. The Winter Reception example is independently authored and not a migrated version of the original story.

## Start here

- Hosts: [QUICKSTART.md](QUICKSTART.md)
- AI editors: [AGENTS.md](AGENTS.md), then [ai/START_HERE.md](ai/START_HERE.md)
- Contributors: [CONTRIBUTING.md](CONTRIBUTING.md)
- Maintainers: [docs/PROJECT_CHARTER.md](docs/PROJECT_CHARTER.md), [docs/PUBLICATION.md](docs/PUBLICATION.md)

```sh
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
make validate test build release
```

On systems without make use `python scripts/rudolph.py validate`, `python -m pytest -q`, `python scripts/rudolph.py build`, `python scripts/rudolph.py release`.

Default scenario: `winter-reception`. Set `SCENARIO=other-slug` for make or pass `--scenario other-slug` to the script. Build artifacts live under `dist/`; they are not source-of-truth. The shared player PDF is spoiler-limited; individual dossiers and staged evidence are distributed only by the GM. A public source repository is inherently readable: player secrecy is procedural, not access control.

## License

Software is licensed under [MIT](LICENSES/MIT.txt); original scenarios, documentation and visual content under [CC BY 4.0](LICENSES/CC-BY-4.0.md). Use, adapt and share, including commercially, under the applicable terms. See [LICENSE.md](LICENSE.md) for scope and exclusions, and [NOTICE.md](NOTICE.md) for attribution. Independent project, not affiliated with Cluedo/Clue or Hasbro. Private Dinner Edition material is excluded.

## Reference scenarios

- `winter-reception`: English, four players, 25-minute demonstration.
- `last-telegram`: Dutch, six players, 90-minute fictional Christmas mystery; host guide and three staged clues. Development preview; human playtest pending. Build with `make release SCENARIO=last-telegram`.

For AI-driven variants see [AI augmentation contract](ai/AUGMENTATION.md).

## Christmas Deco print system

Use `make release SCENARIO=last-telegram PROFILE=color` or `PROFILE=mono`. The latter builds in a separate directory. For spoiler-free A4/A5 specimens, run `make design-preview PROFILE=color` (or mono). See [visual design system](docs/VISUAL_DESIGN_SYSTEM.md) and [printing guide](docs/PRINT_GUIDE.md). Physical proof is still required.
