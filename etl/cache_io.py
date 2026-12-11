"""Export numbered work chunks and import results into the caches.
  export tr  <start> <n>  -> prints 'i|sentence'
  import tr  <file>       -> lines 'i|zh|en'
  export gen <start> <n>  -> prints 'i|word|pos|en_meaning|forms'
  import gen <file>       -> lines 'i|example with {target}|zh|en'
"""
import json, sys, os
mode, kind = sys.argv[1], sys.argv[2]
src = {"tr": "work/tr_todo.tsv", "gen": "work/gen_todo.txt"}[kind]
rows = [l for l in open(src, encoding="utf-8").read().split("\n") if l]
if kind == "tr": items = [r.split("\t")[3] for r in rows]
else: items = rows
if mode == "export":
    a, n = int(sys.argv[3]), int(sys.argv[4])
    for i in range(a, min(a + n, len(items))): print(f"{i}|{items[i]}")
else:
    cf = {"tr": "work/tr_cache.json", "gen": "work/gen_cache.json"}[kind]
    cache = json.load(open(cf, encoding="utf-8")) if os.path.exists(cf) else {}
    ok = bad = 0
    for l in open(sys.argv[3], encoding="utf-8"):
        p = [x.strip() for x in l.rstrip("\n").split("|")]
        try:
            i = int(p[0])
            if kind == "tr" and len(p) == 3:
                cache[items[i]] = {"reject": True} if p[1] == "X" else {"zh": p[1], "en": p[2], "by": "Claude"}; ok += 1
            elif kind == "gen" and len(p) == 4 and "{" in p[1]:
                cache[items[i].split("|")[0]] = {"ex": p[1], "zh": p[2], "en": p[3], "by": "Claude"}; ok += 1
            else: bad += 1
        except Exception: bad += 1
    json.dump(cache, open(cf, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"imported {ok}, rejected {bad}, cache size {len(cache)}")
