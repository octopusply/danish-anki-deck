import sys, collections
sys.path.insert(0,'/home/claude/dansk'); sys.path.insert(0,'/home/claude/dansk/src')
import importlib; import entries_all; importlib.reload(entries_all)
from build import validate
E=entries_all.E
errs=validate(E)
lem=collections.Counter(e['lemma'].lower() for e in E)
dups=[l for l,c in lem.items() if c>1]
print('counts',dict(collections.Counter(e['cefr'] for e in E)),'total',len(E))
print('errors',len(errs)); [print(' ',x) for x in errs[:40]]
