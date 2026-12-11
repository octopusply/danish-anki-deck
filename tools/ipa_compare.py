import sys, collections, unicodedata
sys.path.insert(0,'src'); from entries_all import E
W='/home/claude/ext/wikipron/data/scrape/tsv/'
wp=collections.defaultdict(set)
for f in ('dan_latn_broad.tsv','dan_latn_narrow.tsv'):
    for line in open(W+f,encoding='utf-8'):
        w,p=line.rstrip('\n').split('\t'); wp[w].add(p.replace(' ',''))
def norm(s):
    s=unicodedata.normalize('NFD',s)
    for ch in 'ˈˌːˀʰˢ ̯̩̥̊̈.‿': s=s.replace(ch,'')
    tr={'b':'P','p':'P','d':'T','t':'T','ɡ':'K','g':'K','k':'K','ʋ':'v','ɣ':'j','ɪ':'j','ʊ':'w','ʁ':'r','ɐ':'r','ɒ':'ɔ','ɑ':'a','œ':'ø','ɛ':'e','æ':'e','ʌ':'ɔ','ɔ':'ɔ','o':'ɔ','u':'u','i':'i','y':'y'}
    return ''.join(tr.get(c,c) for c in s)
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        p,d[0]=d[0],i
        for j,cb in enumerate(b,1):
            p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(ca!=cb))
    return d[-1]
lv=sys.argv[1:] or ['A2']
n=fl=0
for e in E:
    if e['cefr'] not in lv or ' ' in e['lemma']: continue
    vs=wp.get(e['lemma'])
    if not vs: continue
    n+=1; mine=norm(e['ipa'].split()[0])
    best=min(lev(mine,norm(v)) for v in vs)
    if best>=2: fl+=1; print(f"{e['key']:<14} mine={e['ipa']:<16} wp={sorted(vs)}")
print('compared',n,'flagged',fl)
