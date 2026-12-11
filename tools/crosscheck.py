import sys, csv, collections
sys.path.insert(0, '/home/claude/dansk/src')
from entries_pilot import E
W='/home/claude/ext/wikipron/data/scrape/tsv/'
wp=collections.defaultdict(list)
for f,tag in (('dan_latn_broad.tsv','B'),('dan_latn_narrow.tsv','N')):
    for line in open(W+f,encoding='utf-8'):
        w,p=line.rstrip('\n').split('\t'); wp[w].append(tag+':'+p.replace(' ',''))
rank={}
for i,line in enumerate(open('/home/claude/ext/FrequencyWords/content/2018/da/da_50k.txt',encoding='utf-8'),1):
    rank.setdefault(line.split()[0],i)
for e in E:
    head=e['lemma'].replace(' sig','').replace('have ','').split()
    hw=e['key'] if e['key'] in wp else head[-1] if len(head)==1 else e['lemma']
    r=[rank.get(h,'-') for h in e['lemma'].replace(' sig','').split()]
    print(f"{e['cefr']} {e['lemma']:<15} rank={r} mine={e['ipa']:<18} wp={wp.get(e['lemma'].replace(' sig',''), wp.get(head[0],[]))}")
