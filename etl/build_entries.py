#!/usr/bin/env python3
"""Turn work/ddo.json (+ my hand-written A2 entries) into deck entries.

Rules (all programmatic):
  level   A2 = key exists in my A2 set; otherwise DDO frequency rank:
          rank <= A1_CUTOFF skipped (too basic), <= B1_MAX -> B1, else B2.
          Levels are frequency bands, not official CEFR.
  merge   my A2 entry keeps its example, translations and cloze; DDO supplies
          IPA (when complete) and the word recording.
  DDO-only  meaning = first sense labels; example = shortest DDO example of the
          first two senses that is 5-16 words and contains the headword or one
          of its inflected forms (that form becomes the cloze target).
  translations of DDO examples come from work/tr_cache.json; missing ones are
          written to work/tr_todo.txt and the entry is held back.

    python -I etl/build_entries.py --pilot 20 --out work/entries_pilot20.json
"""
import argparse, json, os, re, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from entries_all import E as MINE
from build import media_names

A1_CUTOFF = 300      # DSL rank: lemmas above this and not in my A2 count as A1
B1_COUNT, B2_COUNT = 1200, 1000
POS2DSL = {"noun": "NC", "verb": "V", "adjective": "A", "adverb": "D"}
DSL = {}
for _i, _l in enumerate(open(os.path.join(os.path.dirname(__file__), "..", "sources", "freq-30k-ex.txt"), encoding="utf-8"), 1):
    _t, _w, _f = _l.rstrip("\n").split("\t")
    DSL.setdefault((_w, _t), _i); DSL.setdefault((_w, "*"), _i)


A1_STOP = set(open(os.path.join(os.path.dirname(__file__), "a1_stoplist.txt"), encoding="utf-8").read().split("\n", 1)[1].split())
A1_STOP |= {"januar", "februar", "marts", "april", "maj", "juni", "juli", "august", "september", "oktober",
            "november", "december", "mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag"}
FULL = {}
for _l in open(os.path.join(os.path.dirname(__file__), "..", "sources", "ddo-fullforms_251126.csv"), encoding="utf-8"):
    _p = _l.rstrip("\n").split("\t")
    if len(_p) >= 4: FULL.setdefault((_p[1], _p[3].split()[0].rstrip(".")), []).append(_p[0])
DDO_POS = {"noun": "sb", "verb": "vb", "adjective": "adj", "adverb": "adv"}


def clean_forms(word, pos, variants):
    bad = any(re.search(r"\s|\(|betydning|eller|uofficiel|som |præteritum|^-.*-|\.\.", v) for v in variants)
    if variants and not bad:
        return [word if v == "-" else v for v in variants]
    forms = [f for f in FULL.get((word, DDO_POS.get(pos, "")), []) if f != word and not f.endswith(("s", "'s")) or pos == "verb" and f != word]
    seen = []
    for f in forms:
        if f not in seen and not f.endswith("es") or pos == "verb" and f not in seen: seen.append(f)
    return seen[:4]


import collections as _c
WP = _c.defaultdict(set)
for _f in ("dan_latn_narrow.tsv", "dan_latn_broad.tsv"):
    _p = "/home/claude/ext/wikipron/data/scrape/tsv/" + _f
    if os.path.exists(_p):
        for _l in open(_p, encoding="utf-8"):
            _w, _i = _l.rstrip("\n").split("\t"); WP[_w].add(_i.replace(" ", ""))


def dsl_rank(lemma, pos):
    return DSL.get((lemma, POS2DSL.get(pos, "?")), DSL.get((lemma, "*"), 10**6))
SKIP_POS = {"symbol", "abbreviation", "sidsteled", "førsteled", "egennavn", "numeral"}
MEDIA_SRC = "/home/claude/p1/rel/x_Chinese"


def ipa_features(ipa):
    f = []
    if "ˀ" in ipa: f.append("stød")
    if "ð" in ipa: f.append("soft d [ð]")
    if "ɐ" in ipa or "ʌ" in ipa and "r" in ipa: pass
    if ipa.count("ˈ") and not ipa.lstrip().startswith("ˈ"): f.append("stress not on first syllable")
    return "; ".join(f)


def forms_of(word, variants):
    out = {word.lower()} | {v.lower() for v in variants if not v.startswith("-")}
    for v in variants:  # '-en' style suffixes
        if v.startswith("-"): out.add(word.lower() + v[1:].lower())
    return out


RANK = {}
for _i, _l in enumerate(open("/home/claude/ext/FrequencyWords/content/2018/da/da_50k.txt", encoding="utf-8"), 1):
    RANK.setdefault(_l.split()[0], _i)
BAD = {"fuck", "lort", "pis", "satan", "fanden", "helvede", "kraftedeme", "røv", "pik", "kneppe", "luder", "idiot"}


def pick_example(w, tier=1):
    """Easiest example: highest share of tokens in the top-5000 subtitle words.
    tier 1: 6-14 words, ease>=0.8; tier 2: 5-18 words, ease>=0.6."""
    lo, hi, min_ease = (6, 14, 0.8) if tier == 1 else (5, 18, 0.6)
    forms = forms_of(w["word"], w["variants"])
    best = None
    for b in w["blocks"][:1]:
        for s in b["senses"][:2 if tier == 1 else 4]:
            for ex in s["examples"]:
                if any(c in ex for c in "[]()…–—\"«»:;") or len(re.findall(r"[.!?]", ex.rstrip(".!?"))) > 0: continue
                toks = re.findall(r"[\wæøåÆØÅ]+", ex)
                low = [t.lower() for t in toks]
                if not lo <= len(toks) <= hi or BAD & set(low) or any(t.isdigit() for t in toks): continue
                hit = next((t for t in toks if t.lower() in forms), None)
                if not hit: continue
                others = [t for t in low if t not in forms]
                ease = sum(RANK.get(t, 99999) <= 5000 for t in others) / max(1, len(others))
                score = (ease, -len(toks))
                if best is None or score > best[0]:
                    best = (score, ex, hit)
    if not best or best[0][0] < min_ease: return None
    _, ex, hit = best
    marked = re.sub(r"(?<![\wæøå])" + re.escape(hit) + r"(?![\wæøå])", "{" + hit + "}", ex, count=1)
    if not marked.endswith((".", "!", "?")): marked += "."
    return marked[0].upper() + marked[1:]


def labels(w, key):
    b = w["blocks"][0]
    zs = [s["short"] for s in b["senses"][:2] if s.get("short")]
    es = [s.get("en_short", "") for s in b["senses"][:2] if s.get("en_short")]
    return "；".join(dict.fromkeys(zs)), "; ".join(dict.fromkeys(es))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ddo", default="work/ddo.json")
    ap.add_argument("--pilot", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--media", default="media")
    a = ap.parse_args()
    D = json.load(open(a.ddo, encoding="utf-8"))
    Q, inv = D["words"], D["media_index"]
    W = {}  # lemma -> record with the best (lowest) rank among its query forms
    for q, w in sorted(Q.items(), key=lambda x: x[1]["rank"]):
        if not w["blocks"]: continue
        lem = re.sub(r"\s*\d+$", "", w["blocks"][0]["head"]).strip()
        if lem not in W:
            W[lem] = dict(w, word=lem, query_forms=[q])
        else:
            W[lem]["query_forms"].append(q)
    cache = json.load(open("work/tr_cache.json", encoding="utf-8")) if os.path.exists("work/tr_cache.json") else {}
    gen = json.load(open("work/gen_cache.json", encoding="utf-8")) if os.path.exists("work/gen_cache.json") else {}
    gen_todo = []
    mineA2 = {e["key"]: e for e in MINE}
    mine_lem = {e["lemma"] for e in MINE} | {e["lemma"].replace(" sig", "") for e in MINE} | {e["key"] for e in MINE}
    os.makedirs(a.media, exist_ok=True)

    def attach_audio(key, w):
        for g in w["groups"]:
            for f in g["audio_ok"]:
                dst = os.path.join(a.media, media_names(key)[0])
                shutil.copyfile(os.path.join(MEDIA_SRC, inv[f]), dst)
                return f
        return None

    def full_ipa(w):
        for g in w["groups"]:
            for i in g["ipa"]:
                if not i.startswith("-") and not i.endswith("-"):
                    return i
        return None

    out, todo, stats = [], [], {"merged": 0, "ddo_only": 0, "held_no_example": 0, "held_no_translation": 0}
    # 1. my A2 entries, enriched from DDO
    a2keys = list(mineA2)
    if a.pilot: a2keys = [k for k in a2keys if mineA2[k]["lemma"] in W][: a.pilot * 3 // 10]
    for k in a2keys:
        e = dict(mineA2[k]); w = W.get(e["lemma"])
        if w:
            ip = full_ipa(w)
            if ip:
                e["ipa_mine"] = e["ipa"]; e["ipa"] = ip; e["ipa_status"] = "DDO"
            f = attach_audio(k, w)
            e["word_audio_src"] = f"DDO {f}" if f else ""
            e["source"] = (f"Entry and example: hand-written (Claude), reviewed; IPA and word audio: DDO via "
                           f"ankidkdeck v2.0 (personal use); DDO rank {w['rank']}; level: teaching judgement")
            stats["merged"] += 1
        out.append(e)
    # 2. DDO-only words by frequency band
    cands = []
    for word, w in W.items():
        if word in mine_lem or not w["blocks"] or not w["groups"]: continue
        g = w["groups"][0]
        if g["pos"] not in {"noun", "verb", "adjective", "adverb"} or not word.isalpha() or word[0].isupper(): continue
        r = dsl_rank(word, g["pos"])
        if r <= A1_CUTOFF or r >= 10**6 or word in A1_STOP: continue
        cands.append((r, word, w))
    cands.sort()
    ranked = []
    for r, word, w in cands:
        w["dsl_rank"] = r; ranked.append((word, w))
    ranked = ranked[: B1_COUNT + B2_COUNT]
    cands = [(word, w, "B1" if i < B1_COUNT else "B2") for i, (word, w) in enumerate(ranked)]
    if a.pilot:
        n_rest = a.pilot - len(out); b1 = [c for c in cands if c[2] == "B1"]; b2 = [c for c in cands if c[2] == "B2"]
        h = n_rest // 2
        cands = b1[:: max(1, len(b1) // (h + 1))][1:h + 1] + b2[:: max(1, len(b2) // (n_rest - h + 1))][1:n_rest - h + 1]
    for word, w, lvl in cands:
        ex = pick_example(w, 1)
        if ex and cache.get(ex.replace("{", "").replace("}", ""), {}).get("reject"): ex = None
        ex_src = "DDO"
        if not ex:
            gx = gen.get(word)
            if not gx:
                b = w["blocks"][0]["senses"][0]
                gen_todo.append(f"{word}|{w['groups'][0]['pos']}|{b.get('en_short','')}|{','.join(clean_forms(word, w['groups'][0]['pos'], w['variants'])[:3])}")
                stats["held_no_example"] += 1; continue
            ex, ex_src = gx["ex"], "Claude"
            cache.setdefault(ex.replace("{", "").replace("}", ""), {"zh": gx["zh"], "en": gx["en"]})
        plain = ex.replace("{", "").replace("}", "")
        tr = cache.get(plain)
        if not tr: todo.append(f"{word}\t{lvl}\t{w['dsl_rank']}\t{plain}"); stats["held_no_translation"] += 1; continue
        g = w["groups"][0]; zh, en = labels(w, word)
        ip = full_ipa(w); ip_status = "DDO"
        if not ip:
            part = next((i for g2 in w["groups"] for i in g2["ipa"] if i.startswith("-")), None)
            if part:
                for k in range(len(word) - 2, 1, -1):
                    PREF = {"af": "ˈɑw", "til": "ˈte", "op": "ˈʌb", "ud": "ˈuð", "ind": "ˈen", "over": "ˈɒwɐ", "an": "ˈan",
                            "på": "ˈpʰɔ", "om": "ˈʌm", "ned": "ˈneð", "med": "ˈmɛ", "under": "ˈɔnɐ", "fra": "ˈfʁɑ", "mod": "ˈmoð",
                            "frem": "ˈfʁɑm", "for": "ˈfɒ", "bag": "ˈbæːˀ", "efter": "ˈɛfdɐ", "gen": "ˈɡɛn", "mis": "ˈmis"}
                    head = W.get(word[:k])
                    hip = PREF.get(word[:k]) or (full_ipa(head) if head else None)
                    if hip and "ˈ" not in hip: hip = "ˈ" + hip
                    if hip:
                        ip = hip + part[1:]; ip_status = f"assembled from DDO parts ({word[:k]} + -{word[k:]})"; break
            if not ip and word in WP:
                ip = sorted(WP[word])[0]; ip_status = "WikiPron (Wiktionary)"
        cf = clean_forms(word, g["pos"], w["variants"])
        infl = ", ".join([word] + cf)
        if g["pos"] == "noun" and g["gender"] in ("en", "et"): infl = f"{g['gender']} {infl}"
        e = {"key": word, "lemma": word, "cefr": lvl, "pos": g["pos"],
             "gender": g["gender"] if g["gender"] in ("en", "et") else ("en" if g["pos"] == "noun" else ""),
             "zh": zh, "en": en, "infl": infl if cf else "(see DDO)",
             "ipa": ip or "", "ipa_status": ip_status if ip else "missing",
             "note": ipa_features(ip or ""),
             "colloc": "; ".join(c["da"] for c in w["collocations"][:3]),
             "ex": ex, "ex_zh": tr["zh"], "ex_en": tr["en"], "reg": "unmarked",
             "topics": "ddo", "source": (f"DDO via ankidkdeck v2.0 (personal use): meaning, IPA, forms, word audio; example: {ex_src}; "
                                         f"DSL lemma rank {w['dsl_rank']} (freq-30k, dsl.dk, DSL open licence); level: DSL frequency band; example translation: Claude")}
        if not ip: stats["dropped_no_ipa"] = stats.get("dropped_no_ipa", 0) + 1; continue
        f = attach_audio(word, w); e["word_audio_src"] = f"DDO {f}" if f else ""
        out.append(e); stats["ddo_only"] += 1
    ddo_only = sorted([e for e in out if e.get("topics") == "ddo"], key=lambda e: W[e["key"]]["dsl_rank"])
    n_b1 = round(len(ddo_only) * 0.55)
    for i, e in enumerate(ddo_only):
        e["cefr"] = "B1" if i < n_b1 else "B2"
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    open("work/tr_todo.tsv", "w", encoding="utf-8").write("\n".join(todo))
    open("work/gen_todo.txt", "w", encoding="utf-8").write("\n".join(gen_todo))
    print(f"entries={len(out)} {stats} -> {a.out}; translations needed: {len(todo)}, examples to write: {len(gen_todo)}")


if __name__ == "__main__":
    main()
