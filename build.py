#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Dansk A2-B2 Anki deck.

    python build.py                      # pilot entries, no MP3s -> TTS fallback
    python build.py --media media        # embed any MP3s found in ./media
    python build.py --no-listening --no-production   # phase in templates later

IDs are fixed constants and note GUIDs are derived from each entry's "key",
so re-importing a rebuilt deck updates existing notes and keeps review history.
"""
import argparse, csv, hashlib, json, importlib.util, os, re, sys, unicodedata
import genanki

# ---- permanent identifiers: never change these after the first import ----
MODEL_ID = 1733905201
DECK_IDS = {"root": 1733905210, "A2": 1733905211, "B1": 1733905212, "B2": 1733905213}
ROOT = "Dansk A2–B2"
SUBDECK = {"A2": "01 A2", "B1": "02 B1", "B2": "03 B2"}
GUID_NS = "dansk-a2b2-v1"

FIELDS = ["Lemma", "Key", "CEFR", "POS", "Gender", "Meaning_ZH", "Meaning_EN",
          "Inflections", "IPA", "IPA_Status", "Pronunciation_Note", "Collocations",
          "Example_DA", "Example_Cloze", "Target_Form", "Example_ZH", "Example_EN",
          "Word_Audio", "Sentence_Audio", "Register", "Source",
          "Enable_Listening", "Enable_Production"]

# Real MP3 if present, otherwise Anki's on-device Danish TTS.
WA = ("{{#Word_Audio}}{{Word_Audio}}{{/Word_Audio}}"
      "{{^Word_Audio}}{{tts da_DK speed=0.9:Lemma}}{{/Word_Audio}}")
SA = ("{{#Sentence_Audio}}{{Sentence_Audio}}{{/Sentence_Audio}}"
      "{{^Sentence_Audio}}{{tts da_DK:Example_DA}}{{/Sentence_Audio}}")

HEAD = '<div class="tag">{{CEFR}} · {{POS}}{{#Gender}} · {{Gender}}{{/Gender}}</div>'
MEANING = '<div class="mean"><div class="zh">{{Meaning_ZH}}</div><div class="en">{{Meaning_EN}}</div></div>'
PRON = ('<div class="pron"><span class="ipa">[{{IPA}}]</span> ' + WA + '</div>'
        '{{#Pronunciation_Note}}<div class="note">{{Pronunciation_Note}}</div>{{/Pronunciation_Note}}')
INFL = '<div class="row"><span class="lbl">Former</span>{{Inflections}}</div>'
COLL = '{{#Collocations}}<div class="row"><span class="lbl">Forbindelser</span>{{Collocations}}</div>{{/Collocations}}'
EX = ('<div class="ex"><div class="da">{{Example_DA}} ' + SA + '</div>'
      '<div class="tr">{{Example_ZH}}</div><div class="tr">{{Example_EN}}</div></div>')
FOOT = '<div class="foot">IPA: {{IPA_Status}} · {{Register}}</div>'

T_RECOG = {
    "name": "1 Recognition",
    "qfmt": HEAD + '<div class="word">{{Lemma}}</div>',
    "afmt": HEAD + '<div class="word">{{Lemma}}</div><hr id="answer">'
            + MEANING + PRON + INFL + COLL + EX + FOOT,
}
T_LISTEN = {
    "name": "2 Listening",
    "qfmt": '{{#Enable_Listening}}<div class="tag">Lyt · 听</div>'
            '<div class="big-audio">' + WA + '</div>{{/Enable_Listening}}',
    "afmt": '<div class="tag">Lyt · 听</div><div class="big-audio">' + WA + '</div><hr id="answer">'
            '<div class="word">{{Lemma}}</div>' + MEANING
            + '<div class="pron"><span class="ipa">[{{IPA}}]</span></div>'
            + '{{#Pronunciation_Note}}<div class="note">{{Pronunciation_Note}}</div>{{/Pronunciation_Note}}'
            + EX + FOOT,
}
T_PROD = {
    "name": "3 Production",
    "qfmt": '{{#Enable_Production}}<div class="tag">Sig det · 说出来</div>'
            '<div class="mean"><div class="zh big">{{Meaning_ZH}}</div></div>'
            '<div class="ex"><div class="da">{{Example_Cloze}}</div><div class="tr">{{Example_ZH}}</div></div>{{/Enable_Production}}',
    "afmt": '<div class="tag">Sig det · 说出来</div>'
            '<div class="mean"><div class="zh big">{{Meaning_ZH}}</div></div><hr id="answer">'
            '<div class="answer">{{Target_Form}}</div>'
            '<div class="word small">{{Lemma}} ' + WA + '</div>'
            '<div class="ex"><div class="da">{{Example_DA}} ' + SA + '</div>'
            '<div class="tr">{{Example_ZH}}</div><div class="tr">{{Example_EN}}</div></div>' + FOOT,
}

CSS = r"""
.card{font-family:-apple-system,"Helvetica Neue","Segoe UI",Roboto,"PingFang SC","Noto Sans CJK SC",sans-serif;
 font-size:18px;line-height:1.5;text-align:left;color:#1d1d1f;background:#fff;padding:18px 16px;max-width:560px;margin:0 auto}
.tag{font-size:12px;letter-spacing:.04em;color:#8a8a8e;text-transform:uppercase;margin-bottom:6px}
.word{font-size:38px;font-weight:650;line-height:1.15;margin:4px 0 2px;word-break:break-word}
.word.small{font-size:22px;margin-top:10px}
.answer{font-size:34px;font-weight:650;color:#0a6e4f}
.mean{margin:10px 0}.zh{font-size:20px}.zh.big{font-size:26px;font-weight:600}.en{color:#555;font-size:16px}
.pron{margin:8px 0 2px}.ipa{font-family:"Charis SIL","Doulos SIL","Gentium Plus","Noto Sans","Lucida Grande",serif;font-size:19px}
.note{font-size:14px;color:#6b4e00;background:#fff6dc;border-radius:8px;padding:6px 10px;margin:6px 0}
.row{font-size:15px;margin:6px 0}.lbl{display:block;font-size:11px;letter-spacing:.04em;color:#8a8a8e;text-transform:uppercase}
.ex{border-left:3px solid #4c7cf3;padding:6px 0 6px 12px;margin:14px 0}
.ex .da{font-size:19px;font-weight:500}.ex .tr{font-size:15px;color:#555}
.big-audio{text-align:center;margin:24px 0}.big-audio .replay-button svg{width:56px;height:56px}
.foot{font-size:11px;color:#a0a0a5;margin-top:14px}
hr#answer{border:0;border-top:1px solid #e5e5ea;margin:14px 0}
.cloze-gap{color:#4c7cf3;font-weight:700}
.nightMode.card,.night_mode .card,.card.night_mode{color:#f2f2f7;background:#1c1c1e}
.nightMode .en,.nightMode .ex .tr,.night_mode .en,.night_mode .ex .tr{color:#b0b0b8}
.nightMode .note,.night_mode .note{color:#ffd88a;background:#3a3020}
.nightMode .answer,.night_mode .answer{color:#5fd3a5}
.nightMode hr#answer,.night_mode hr#answer{border-top-color:#3a3a3c}
"""

MODEL = genanki.Model(MODEL_ID, "Dansk A2-B2 (v1)",
                      fields=[{"name": f} for f in FIELDS],
                      templates=[T_RECOG, T_LISTEN, T_PROD], css=CSS, sort_field_index=0)
# genanki's own req check cannot see {{tts ...}} tags and would demand an MP3 for
# Listening cards. Set it explicitly: Recognition needs Lemma; Listening and
# Production need only their Enable_ switch (Lemma/Meaning_ZH are always filled).
MODEL.__dict__["_req"] = [[0, "any", [FIELDS.index("Lemma")]],
                          [1, "all", [FIELDS.index("Enable_Listening")]],
                          [2, "all", [FIELDS.index("Enable_Production")]]]


class Note(genanki.Note):
    @property
    def guid(self):
        return genanki.guid_for(GUID_NS, self.fields[1])  # Key field


def ascii_slug(s):
    s = s.replace("æ", "ae").replace("ø", "oe").replace("å", "aa")
    s = s.replace("Æ", "Ae").replace("Ø", "Oe").replace("Å", "Aa")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def media_names(key):
    slug = ascii_slug(key) + "-" + hashlib.sha1(key.encode()).hexdigest()[:6]
    return f"dansk_{slug}_w.mp3", f"dansk_{slug}_s.mp3"


def split_example(ex):
    plain = re.sub(r"[{}]", "", ex)
    cloze = re.sub(r"\{[^}]*\}", "＿＿", ex)
    cloze = re.sub(r"(＿＿)(\s+＿＿)+", "＿＿ ＿＿", cloze)
    cloze = cloze.replace("＿＿", '<span class="cloze-gap">_____</span>')
    target = " ".join(re.findall(r"\{([^}]*)\}", ex))
    return plain, cloze, target


def tags_for(e):
    t = [f"cefr::{e['cefr']}", f"pos::{e['pos']}", f"register::{e['reg']}"]
    t += [f"topic::{x.strip()}" for x in e["topics"].split(",") if x.strip()]
    ipa, note = e["ipa"], e.get("note", "").lower()
    if "ˀ" in ipa: t.append("pron::stod")
    if "ð" in ipa: t.append("pron::blodt-d")
    if "ɐ" in ipa: t.append("pron::vocalised-r")
    if "silent" in note: t.append("pron::silent-letter")
    if "reduced" in note or "dropped" in note or "n̩" in ipa or "l̩" in ipa: t.append("pron::reduction")
    if re.search(r"ˈ", ipa) and not ipa.lstrip().startswith("ˈ"): t.append("pron::non-initial-stress")
    if e.get("ipa_status") == "unverified": t.append("qa::ipa-unverified")
    return [x.replace(" ", "-") for x in t]


def load_entries(path):
    if path.endswith(".json"):
        return json.load(open(path, encoding="utf-8"))
    spec = importlib.util.spec_from_file_location("entries", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.E


def validate(entries):
    errs, keys, req = [], set(), ["key", "lemma", "cefr", "pos", "zh", "en", "infl", "ipa",
                                  "ex", "ex_zh", "ex_en", "reg", "topics"]
    for e in entries:
        for r in req:
            if not str(e.get(r, "")).strip(): errs.append(f"{e.get('key')}: missing {r}")
        if e["key"] in keys: errs.append(f"duplicate key {e['key']}")
        keys.add(e["key"])
        if e["cefr"] not in SUBDECK: errs.append(f"{e['key']}: bad CEFR {e['cefr']}")
        if e["pos"] == "noun" and e.get("gender") not in ("en", "et", "pl"): errs.append(f"{e['key']}: noun without en/et")
        if e["pos"] == "verb" and len(e["infl"].split(",")) < 4: errs.append(f"{e['key']}: verb needs 4 forms")
        if "{" not in e["ex"]: errs.append(f"{e['key']}: no {{target}} in example")
        if e["ex"].count("{") != e["ex"].count("}"): errs.append(f"{e['key']}: unbalanced braces")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entries", default="src/entries_all.py")
    ap.add_argument("--meta", default="src/meta.tsv", help="per-entry IPA status / source notes")
    ap.add_argument("--media", default="media")
    ap.add_argument("--out", default=None)
    ap.add_argument("--tsv", default=None)
    ap.add_argument("--levels", default="A2,B1,B2", help="comma list, e.g. A2")
    ap.add_argument("--no-listening", action="store_true")
    ap.add_argument("--no-production", action="store_true")
    a = ap.parse_args()

    levels = [x.strip() for x in a.levels.split(",")]
    tag = "-".join(levels) if levels != ["A2", "B1", "B2"] else "A2-B2"
    a.out = a.out or f"dist/Dansk_{tag}.apkg"
    a.tsv = a.tsv or f"dist/Dansk_{tag}.tsv"
    entries = [e for e in load_entries(a.entries) if e["cefr"] in levels]
    meta = {}
    if os.path.exists(a.meta):
        with open(a.meta, encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"): meta[row["key"]] = row
    for e in entries:
        m = meta.get(e["key"], {})
        e["ipa_status"] = e.get("ipa_status") or m.get("ipa_status", "unverified")
        e["source"] = e.get("source") or m.get("source", "")
    errs = validate(entries)
    if errs:
        print("VALIDATION FAILED:\n  " + "\n  ".join(errs)); sys.exit(1)

    decks = {"root": genanki.Deck(DECK_IDS["root"], ROOT)}
    for lvl, name in SUBDECK.items():
        decks[lvl] = genanki.Deck(DECK_IDS[lvl], f"{ROOT}::{name}")
    media_files, rows, audio_w, audio_s = [], [], 0, 0

    for e in entries:
        plain, cloze, target = split_example(e["ex"])
        wname, sname = media_names(e["key"])
        wfield = sfield = ""
        if os.path.isfile(os.path.join(a.media, wname)) and os.path.getsize(os.path.join(a.media, wname)) > 1000:
            wfield = f"[sound:{wname}]"; media_files.append(os.path.join(a.media, wname)); audio_w += 1
        if os.path.isfile(os.path.join(a.media, sname)) and os.path.getsize(os.path.join(a.media, sname)) > 1000:
            sfield = f"[sound:{sname}]"; media_files.append(os.path.join(a.media, sname)); audio_s += 1
        vals = {
            "Lemma": e["lemma"], "Key": e["key"], "CEFR": e["cefr"], "POS": e["pos"],
            "Gender": e.get("gender", ""), "Meaning_ZH": e["zh"], "Meaning_EN": e["en"],
            "Inflections": e["infl"], "IPA": e["ipa"], "IPA_Status": e["ipa_status"],
            "Pronunciation_Note": e.get("note", ""), "Collocations": e.get("colloc", ""),
            "Example_DA": plain, "Example_Cloze": cloze, "Target_Form": target,
            "Example_ZH": e["ex_zh"], "Example_EN": e["ex_en"],
            "Word_Audio": wfield, "Sentence_Audio": sfield, "Register": e["reg"],
            "Source": e["source"],
            "Enable_Listening": "" if a.no_listening else "y",
            "Enable_Production": "" if a.no_production else "y",
        }
        tags = tags_for(e)
        decks[e["cefr"]].add_note(Note(model=MODEL, fields=[vals[f] for f in FIELDS], tags=tags))
        rows.append({**vals, "Tags": " ".join(tags)})

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    genanki.Package(list(decks.values()), media_files=media_files).write_to_file(a.out)
    with open(a.tsv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS + ["Tags"], delimiter="\t")
        w.writeheader(); w.writerows(rows)
    print(f"notes={len(entries)} word_mp3={audio_w} sentence_mp3={audio_s} -> {a.out}")


if __name__ == "__main__":
    main()
