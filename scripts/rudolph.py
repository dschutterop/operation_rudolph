"""Validate, build and package a community scenario. No network needed."""
import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml
from jsonschema import validate as validate_schema
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[1]


def load(slug):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
        raise ValueError('Invalid scenario slug')
    base = ROOT / 'scenarios' / slug
    data = yaml.safe_load((base / 'scenario.yaml').read_text(encoding='utf-8'))
    validate(data, base)
    return data, base


def read_text(base, name):
    path = (base / name).resolve()
    if not path.is_relative_to(base.resolve()) or path.suffix != '.md' or not path.is_file():
        raise ValueError(f'Invalid Markdown reference: {name}')
    text = path.read_text(encoding='utf-8').strip()
    if not text:
        raise ValueError(f'Empty Markdown: {name}')
    return text


def validate(data, base):
    validate_schema(data, json.loads((ROOT / 'schemas/scenario.schema.json').read_text()))
    if data['slug'] != base.name:
        raise ValueError('Slug does not match directory')
    for key in ('roles', 'rounds', 'evidence'):
        ids = [x['id'] for x in data[key]]
        if len(set(ids)) != len(ids):
            raise ValueError(f'Duplicate {key} ID')
    roles = {r['id'] for r in data['roles']}
    evidence = {e['id'] for e in data['evidence']}
    names = [r['name'].casefold() for r in data['roles']]
    if len(set(names)) != len(names):
        raise ValueError('Duplicate role name')
    assigned = [e for r in data['rounds'] for e in r['evidence']]
    if set(assigned) != evidence or len(assigned) != len(evidence):
        raise ValueError('Evidence must appear exactly once across rounds')
    files = [data['opening']] + [r['dossier'] for r in data['roles']] + [e['file'] for e in data['evidence']]
    if 'gm_guide' in data:
        files.append(data['gm_guide'])
    if len({(base / f).resolve() for f in files}) != len(files):
        raise ValueError('Source file reused across visibility boundaries')
    for f in files:
        read_text(base, f)
    possible = set(roles)
    for e in data['evidence']:
        candidates = set(e['possible_culprits'])
        if not candidates <= roles:
            raise ValueError('Unknown candidate role')
        possible &= candidates
    if possible != {data['solution']['culprit']}:
        raise ValueError(f'Solution not unique or inconsistent: {sorted(possible)}')
    return possible


def build(slug, out=None):
    from weasyprint import HTML
    data, base = load(slug)
    out = Path(out or ROOT / 'dist' / slug)
    # Only replace known generated subdirectories; preserve other output files.
    for kind in ('shared', 'gm'):
        d = out / kind
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    env = Environment(loader=FileSystemLoader(ROOT / 'templates'), autoescape=select_autoescape(['html']))
    template = env.get_template('document.html')
    css = (ROOT / 'templates/style.css').read_text()
    lang = data['language']
    labels = {'en': ('Shared player pack', 'Private dossier', 'Game master only', 'Accusation', 'Your conclusion and supporting evidence:', 'Read the opening. Discuss only released evidence. Do not invent facts. Submit your own conclusion before the reveal.', 'Roles', 'Reveal in this round only'),
              'nl': ('Gedeeld spelerspakket', 'Privédossier', 'Alleen spelleider', 'Beschuldiging', 'Jouw conclusie en onderbouwend bewijs:', 'Lees de opening. Bespreek alleen vrijgegeven bewijs. Verzin geen feiten. Lever je conclusie in vóór de onthulling.', 'Rollen', 'Alleen in deze ronde vrijgeven')}[lang]
    def render(path, heading, classification, paragraphs, roster=None, accusation=False):
        html = template.render(title=data['title'], heading=heading, classification=classification, paragraphs=paragraphs, roster=roster, accusation=accusation, accusation_title=labels[3], accusation_text=labels[4], roster_title=labels[6], css=css, lang=lang)
        HTML(string=html).write_pdf(path)
    roster = [r['name'] for r in data['roles']]
    render(out/'shared/player.pdf', labels[0], labels[0], [read_text(base, data['opening']), labels[5]], roster, True)
    for r in data['roles']:
        render(out/'gm'/f"dossier-{r['id']}.pdf", r['name'], labels[1], [read_text(base,r['dossier'])])
    evidence = {e['id']:e for e in data['evidence']}
    for round_ in data['rounds']:
        for eid in round_['evidence']:
            e = evidence[eid]
            render(out/'gm'/f'evidence-{eid}.pdf', e['title'], f"{labels[7]}: {round_['title']}", [read_text(base,e['file'])])
    # Only GM receives the canonical solution and candidate sets.
    names = {r['id']:r['name'] for r in data['roles']}
    timeline = [f"{r['title']}: {', '.join(r['evidence'])}" for r in data['rounds']]
    render(out/'gm/solution.pdf', labels[2], labels[2], [f"{data['minutes']} min · {len(roster)} players + GM", *timeline, data['solution']['explanation'], f"{data['solution']['culprit']}: {names[data['solution']['culprit']]}"])
    if 'gm_guide' in data:
        guide_title = {'en': 'Game master guide', 'nl': 'Draaiboek spelleider'}[lang]
        render(out/'gm/guide.pdf', guide_title, labels[2], [read_text(base, data['gm_guide'])])
    return out


def release(slug, out=None):
    out = build(slug, out)
    for name in ('shared', 'gm'):
        with zipfile.ZipFile(out/f'{slug}-{name}.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for path in sorted((out/name).glob('*.pdf')):
                z.write(path, path.name)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['validate','build','release'])
    p.add_argument('--scenario', default='winter-reception')
    a = p.parse_args()
    try:
        if a.action == 'validate':
            load(a.scenario)
        elif a.action == 'build':
            build(a.scenario)
        else:
            release(a.scenario)
        print(f'PASS {a.action}: {a.scenario}')
    except Exception as e:
        print(f'FAIL {a.action}: {e}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
