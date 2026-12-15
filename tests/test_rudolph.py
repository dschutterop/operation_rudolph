import copy
import sys
from pathlib import Path
import zipfile
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.rudolph import load, validate, release, read_text

@pytest.fixture
def scenario():
    d,b=load('winter-reception')
    return copy.deepcopy(d),b

def test_baseline(scenario):
    d,b=scenario
    assert validate(d,b)=={'R-02'}

@pytest.mark.parametrize('mutation', ['duplicate','unknown','missing','ambiguous','wrong','shared_source','escape'])
def test_invalid(scenario,mutation):
    d,b=scenario
    if mutation=='duplicate': d['roles'][1]['id']=d['roles'][0]['id']
    elif mutation=='unknown': d['evidence'][0]['possible_culprits'].append('R-99')
    elif mutation=='missing': d['rounds'][1]['evidence']=['E-01']
    elif mutation=='ambiguous': d['evidence'][1]['possible_culprits'].append('R-01')
    elif mutation=='wrong': d['solution']['culprit']='R-01'
    elif mutation=='shared_source': d['opening']=d['roles'][0]['dossier']
    elif mutation=='escape': d['opening']='../../README.md'
    with pytest.raises(ValueError): validate(d,b)

def test_release_distribution(tmp_path):
    out=release('winter-reception',tmp_path/'out')
    with zipfile.ZipFile(out/'winter-reception-shared.zip') as z:
        assert z.namelist()==['player.pdf']
        assert z.read('player.pdf').startswith(b'%PDF')
    with zipfile.ZipFile(out/'winter-reception-gm.zip') as z:
        assert set(z.namelist())=={'solution.pdf','dossier-R-01.pdf','dossier-R-02.pdf','dossier-R-03.pdf','dossier-R-04.pdf','evidence-E-01.pdf','evidence-E-02.pdf'}
        assert all(z.read(n).startswith(b'%PDF') for n in z.namelist())


SCENARIO_ROOT = Path(__file__).resolve().parents[1] / 'scenarios'
SCENARIO_SLUGS = sorted(p.parent.name for p in SCENARIO_ROOT.glob('*/scenario.yaml'))

def test_at_least_one_scenario():
    assert SCENARIO_SLUGS

@pytest.mark.parametrize('slug', SCENARIO_SLUGS)
def test_discovered_scenario(slug):
    data, base = load(slug)
    assert validate(data, base) == {data['solution']['culprit']}

def test_missing_narrative(scenario):
    data, base = scenario
    data['opening'] = 'nonexistent-opening.md'
    with pytest.raises(ValueError, match='Invalid Markdown reference'):
        validate(data, base)


def test_last_telegram_progression():
    data, base = load('last-telegram')
    assert len(data['roles']) == 6 and data['minutes'] == 90
    candidates = {r['id'] for r in data['roles']}
    evidence = {e['id']: set(e['possible_culprits']) for e in data['evidence']}
    sizes = []
    for round_ in data['rounds']:
        for eid in round_['evidence']:
            candidates &= evidence[eid]
        sizes.append(len(candidates))
    assert sizes == [4, 2, 1]
    assert candidates == {'R-02'}
    for omitted in evidence:
        remaining = {r['id'] for r in data['roles']}
        for eid, possible in evidence.items():
            if eid != omitted:
                remaining &= possible
        assert len(remaining) > 1

def test_gm_guide_visibility(tmp_path):
    data, base = load('last-telegram')
    invalid = copy.deepcopy(data)
    invalid['gm_guide'] = invalid['opening']
    with pytest.raises(ValueError, match='visibility'):
        validate(invalid, base)
    invalid['gm_guide'] = 'absent.md'
    with pytest.raises(ValueError, match='Invalid Markdown'):
        validate(invalid, base)
    out = release('last-telegram', tmp_path/'out')
    with zipfile.ZipFile(out/'last-telegram-shared.zip') as z:
        assert z.namelist() == ['player.pdf']
    with zipfile.ZipFile(out/'last-telegram-gm.zip') as z:
        expected = {'solution.pdf', 'guide.pdf'}
        expected |= {f"dossier-{r['id']}.pdf" for r in data['roles']}
        expected |= {f"evidence-{e['id']}.pdf" for e in data['evidence']}
        assert set(z.namelist()) == expected
        assert all(z.read(n).startswith(b'%PDF') for n in z.namelist())

def test_augmentation_reference_migration(tmp_path):
    import shutil
    data, base = load('last-telegram')
    variant = tmp_path/'last-telegram'
    shutil.copytree(base, variant)
    # Structural test only: real adaptation also requires rewriting narrative.
    (variant/'roles/new.md').write_text('Synthetic test role', encoding='utf-8')
    data['roles'].append({'id': 'R-07', 'name': 'Test guest', 'dossier': 'roles/new.md'})
    for e in data['evidence'][:2]:
        e['possible_culprits'].append('R-07')
    assert validate(data, variant) == {'R-02'}
    data['evidence'][2]['possible_culprits'].append('R-07')
    with pytest.raises(ValueError, match='not unique'):
        validate(data, variant)
    data['evidence'][2]['possible_culprits'].remove('R-07')
    data['roles'] = [r for r in data['roles'] if r['id'] != 'R-03']
    with pytest.raises(ValueError, match='Unknown candidate'):
        validate(data, variant)
    for e in data['evidence']:
        e['possible_culprits'] = [r for r in e['possible_culprits'] if r != 'R-03']
    assert validate(data, variant) == {'R-02'}


@pytest.mark.parametrize('profile', ['color', 'mono'])
def test_print_profiles_and_a5(tmp_path, profile):
    from scripts.rudolph import render_document, design_preview
    out = design_preview(tmp_path/profile, profile)
    assert {p.stem for p in out.glob('*.pdf')} == {'cover','dossier','evidence','gm','form','location'}
    assert all(p.read_bytes().startswith(b'%PDF') for p in out.glob('*.pdf'))
    for kind, width_mm, height_mm in [('shared',210,297),('location',210,148)]:
        doc = render_document(tmp_path/f'{kind}-{profile}.pdf', title='Specimen', heading='Sample',
                              classification='Sample only', paragraphs=['Legibility test'], kind=kind, profile=profile)
        assert len(doc.pages) == 1
        assert doc.pages[0].width == pytest.approx(width_mm * 96/25.4, abs=.2)
        assert doc.pages[0].height == pytest.approx(height_mm * 96/25.4, abs=.2)

def test_mono_release_preserves_pack_boundary(tmp_path):
    out = release('last-telegram', tmp_path/'mono', profile='mono')
    with zipfile.ZipFile(out/'last-telegram-shared.zip') as z:
        assert z.namelist() == ['player.pdf']
    with zipfile.ZipFile(out/'last-telegram-gm.zip') as z:
        assert len(z.namelist()) == 11
        assert 'solution.pdf' in z.namelist() and 'guide.pdf' in z.namelist()
