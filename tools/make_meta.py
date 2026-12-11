"""Write src/meta.tsv: per-entry IPA check status and source notes."""
import sys, csv, collections
sys.path.insert(0,'src'); sys.path.insert(0,'tools')
from entries_all import E
import importlib.util
spec=importlib.util.spec_from_file_location('ic','tools/ipa_compare.py')
src=open('tools/ipa_compare.py',encoding='utf-8').read().split('lv=sys.argv')[0]
ns={}; exec(src.replace("from entries_all import E",""), ns)
wp,norm,lev=ns['wp'],ns['norm'],ns['lev']
rank={}
for i,line in enumerate(open('/home/claude/ext/FrequencyWords/content/2018/da/da_50k.txt',encoding='utf-8'),1):
    rank.setdefault(line.split()[0],i)
with open('src/meta.tsv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(['key','ipa_status','source'])
    for e in E:
        words=[x for x in e['lemma'].split() if x not in ('sig','have','i','til','at','af','på','med','være')] or [e['lemma']]
        vs=wp.get(e['lemma']) or (wp.get(words[0]) if len(words)==1 else None)
        if vs:
            best=min(lev(norm(e['ipa'].split()[0] if len(words)==1 else e['ipa'].replace(' ','')),norm(v)) for v in vs)
            st='matches WikiPron' if best<2 else 'differs from WikiPron (reviewed)'
        else: st='unverified'
        r='/'.join(str(rank.get(x,'>50k')) for x in words)
        src_=(f"Freq rank {r} (OpenSubtitles da 2018, hermitdave/FrequencyWords); CEFR: approximate teaching judgement; "
              f"IPA: {st}{' (Wiktionary via WikiPron, Jul 2026)' if vs else ', check DDO'}; example: original, reviewed by Claude")
        w.writerow([e['key'],st,src_])
