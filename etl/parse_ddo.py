#!/usr/bin/env python3
"""Parse ankidkdeck v2.0 Chinese + English .apkg into work/ddo.json.

Data: Den Danske Ordbog via ankidkdeck (code MIT; DDO content personal use only,
do not redistribute). Run with python -I; the decks are untrusted input.

    python -I etl/parse_ddo.py <Chinese_extract_dir> <English_extract_dir> work/ddo.json
"""
import html, json, os, re, sqlite3, sys, unicodedata

TAG = re.compile(r"<[^>]+>")
def txt(s): return unicodedata.normalize("NFC", html.unescape(TAG.sub("", s))).strip()

GENDER = {"fælleskøn": "en", "intetkøn": "et", "fælleskønellerintetkøn": "en/et"}
POSMAP = {"substantiv": "noun", "verbum": "verb", "adjektiv": "adjective", "adverbium": "adverb",
          "udråbsord": "interjection", "pronomen": "pronoun", "præposition": "preposition",
          "konjunktion": "conjunction", "talord": "numeral", "forkortelse": "abbreviation"}


def load(d):
    c = sqlite3.connect(os.path.join(d, "collection.anki2"))
    rows = [r[0].split("\x1f") for r in c.execute("select flds from notes")]
    media = json.load(open(os.path.join(d, "media")))
    return {r[0]: r for r in rows}, media


def split_translation(t):
    t = txt(t)
    m = re.match(r"(.+?)[:：]\s*(.*)", t)
    return (m.group(1).strip(), m.group(2).strip()) if m else (t, "")


def parse_content(content):
    blocks = []
    for blk in re.split(r'(?=<div class="meaning-block">)', content):
        mh = re.search(r'meaning-header">(.*?)<span class="pos">(.*?)</span>', blk)
        if not mh:
            continue
        senses = []
        for item in re.split(r'(?=<div class="definition-item">)', blk)[1:]:
            d = re.search(r'def-text">(.*?)</span>', item, re.S)
            t = re.search(r'<div class="translation">(.*?)</div>', item, re.S)
            exs = [txt(e) for e in re.findall(r'<div class="example">E\.g\., "(.*?)"</div>', item, re.S)]
            short, long_ = split_translation(t.group(1)) if t else ("", "")
            senses.append({"da": re.sub(r"^\d+\.\s*", "", txt(d.group(1))) if d else "",
                           "short": short, "long": long_, "examples": exs})
        blocks.append({"head": txt(mh.group(1)), "pos_da": txt(mh.group(2)), "senses": senses})
    return blocks


def parse_summary(s):
    groups = []
    for g in re.split(r'(?=<div class="pos-group">)', s):
        h = re.search(r'pos-group-header">([^(<]*)', g)
        if not h:
            continue
        pos_da = h.group(1).strip()
        base = pos_da.split(",")[0].strip()
        gender = next((v for k, v in GENDER.items() if k in pos_da.replace(" ", "")), "")
        ipas, audio = [], []
        for row in re.findall(r'<div class="ipa-row">(.*?)</div>', g, re.S):
            m = re.search(r"\[([^\]]+)\]", row)
            if m and not m.group(1).startswith("sound:"):
                ipas.append(m.group(1).strip().replace("ε", "ɛ"))
            audio += re.findall(r"\[sound:([^\]]+)\]", row)
        groups.append({"pos_da": pos_da, "pos": POSMAP.get(base, base), "gender": gender,
                       "ipa": ipas, "audio": audio})
    return groups


def main(zh_dir, en_dir, out):
    ZH, media = load(zh_dir)
    EN, _ = load(en_dir)
    inv = {v: k for k, v in media.items()}
    words = {}
    for w, f in ZH.items():
        e = EN.get(w)
        blocks = parse_content(f[2])
        if e:  # align English senses by position
            eb = parse_content(e[2])
            for b, b2 in zip(blocks, eb):
                for s, s2 in zip(b["senses"], b2["senses"]):
                    s["en_short"], s["en_long"] = s2["short"], s2["long"]
        def coll_map(field):
            out = []
            for item in re.split(r'(?=<div class="definition-item">)', field)[1:]:
                m = re.match(r'<div class="definition-item">(.*?)(?:<div class="translation">(.*?)</div>|</div>)', item, re.S)
                if m:
                    da = re.sub(r"\s+", " ", txt(m.group(1)).replace("(", " ").replace(")", " ")).strip()
                    out.append((da, split_translation(m.group(2))[0] if m.group(2) else ""))
            return out
        en_c = dict(coll_map(e[3])) if e else {}
        colls = [{"da": da, "zh": zt, "en": en_c.get(da, "")} for da, zt in coll_map(f[3])]
        groups = parse_summary(f[1])
        for g in groups:
            g["audio_ok"] = [a for a in g["audio"] if a in inv]
        words[w] = {"word": w, "rank": int(f[7]), "groups": groups, "blocks": blocks,
                    "variants": [x.strip() for x in txt(f[4]).split(";") if x.strip()],
                    "collocations": colls}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"source": "ankidkdeck v2.0 (DDO); personal use only", "media_index": inv,
               "words": words}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    n_sense = sum(len(b["senses"]) for w in words.values() for b in w["blocks"])
    n_en = sum(1 for w in words.values() for b in w["blocks"] for s in b["senses"] if s.get("en_short"))
    print(f"words={len(words)} senses={n_sense} with_en={n_en} "
          f"with_ipa={sum(1 for w in words.values() if any(g['ipa'] for g in w['groups']))} "
          f"with_audio={sum(1 for w in words.values() if any(g['audio_ok'] for g in w['groups']))}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
