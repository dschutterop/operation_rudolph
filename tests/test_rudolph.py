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
