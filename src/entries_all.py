# -*- coding: utf-8 -*-
"""Load all entries: the pilot module plus compact batch files.

Batch files: src/batches/<CEFR>_<nn>.txt, one entry per line, '|' separated:
  lemma[#sense] | pos | gender | zh | en | forms | ipa | note | collocations |
  example ({target} marked) | example_zh | example_en | register | topics
pos: n v adj adv phr prep conj pron interj num
forms omit the headword: noun 'boligen, boliger, boligerne' (no plural: '-' only
definite), verb 'henter, hentede, hentet', adj 'hyggeligt, hyggelige'.
Lines starting with '#' are comments. Empty register = neutral.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
POS = {"n": "noun", "v": "verb", "adj": "adjective", "adv": "adverb", "phr": "phrase",
       "prep": "preposition", "conj": "conjunction", "pron": "pronoun",
       "interj": "interjection", "num": "numeral"}


def _forms(lemma, pos, gender, forms):
    forms = forms.strip()
    if forms.startswith("("):
        return forms
    if pos == "noun":
        return f"{gender} {lemma}, {forms}" if gender in ("en", "et") else forms
    if pos in ("verb", "adjective"):
        return f"{lemma}, {forms}" if forms else "(invariable)"
    return forms or "(invariable)"


def load_batches():
    out = []
    for path in sorted(glob.glob(os.path.join(HERE, "batches", "*.txt"))):
        cefr = os.path.basename(path).split("_")[0]
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            p = [x.strip() for x in line.split("|")]
            if len(p) != 14:
                raise ValueError(f"{path}:{n}: {len(p)} fields: {line[:60]}")
            key, pos, gender, zh, en, forms, ipa, note, coll, ex, exzh, exen, reg, topics = p
            lemma = key.split("#")[0]
            pos = POS.get(pos, pos)
            out.append(dict(key=key, lemma=lemma, cefr=cefr, pos=pos, gender=gender,
                            zh=zh, en=en, infl=_forms(lemma, pos, gender, forms),
                            ipa=ipa, note=note, colloc=coll, ex=ex, ex_zh=exzh, ex_en=exen,
                            reg=reg or "neutral", topics=topics or "general",
                            _src=f"{os.path.basename(path)}:{n}"))
    return out


import importlib.util as _u
_s = _u.spec_from_file_location("entries_pilot", os.path.join(HERE, "entries_pilot.py"))
_m = _u.module_from_spec(_s); _s.loader.exec_module(_m)
E = list(_m.E) + load_batches()
