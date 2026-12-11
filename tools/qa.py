"""QA on the built package: structure, duplicates, fields, media, Unicode."""
import sqlite3, json, zipfile, sys, csv, unicodedata, collections, re
apkg, tsv = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(apkg); z.extractall('/tmp/qa'); media = json.loads(z.read('media'))
c = sqlite3.connect('/tmp/qa/collection.anki2')
model = list(json.loads(c.execute('select models from col').fetchone()[0]).values())[0]
names = [f['name'] for f in model['flds']]
notes = [dict(zip(names, r[0].split('\x1f'))) for r in c.execute('select flds from notes')]
out = []
out.append(f"notes: {len(notes)}")
out.append(f"cards by template: {dict(c.execute('select ord,count(*) from cards group by ord').fetchall())}")
decks = json.loads(c.execute('select decks from col').fetchone()[0])
out.append("cards per deck: " + ", ".join(f"{d['name']}={n}" for d in decks.values()
          for n in [c.execute('select count(*) from cards where did=?', (int(d['id']),)).fetchone()[0]] if n))
lv = collections.Counter(n['CEFR'] for n in notes); out.append(f"CEFR: {dict(sorted(lv.items()))}")
dup_keys = [k for k, v in collections.Counter(n['Key'] for n in notes).items() if v > 1]
dup_lem = [k for k, v in collections.Counter((n['Lemma'], n['Meaning_EN']) for n in notes).items() if v > 1]
guids = [r[0] for r in c.execute('select guid from notes')]
out.append(f"duplicate keys: {dup_keys or 'none'}; duplicate lemma+sense: {dup_lem or 'none'}; unique GUIDs: {len(set(guids))==len(guids)}")
must = ['Lemma','Key','CEFR','POS','Meaning_ZH','Meaning_EN','Inflections','IPA','Collocations',
        'Example_DA','Example_Cloze','Target_Form','Example_ZH','Example_EN','Register','Source']
missing = [(n['Key'], f) for n in notes for f in must if not n[f].strip()]
out.append(f"missing required fields: {missing or 'none'}")
nouns = [n for n in notes if n['POS']=='noun']; out.append(f"nouns with en/et: {sum(n['Gender'] in ('en','et') for n in nouns)}/{len(nouns)}")
refs = [m for n in notes for f in ('Word_Audio','Sentence_Audio') for m in re.findall(r'\[sound:([^\]]+)\]', n[f])]
bad = [r for r in refs if r not in media.values()]
out.append(f"sound refs: {len(refs)}; unresolved: {bad or 'none'}; media files in package: {len(media)}")
out.append(f"word audio MP3: {sum(bool(n['Word_Audio']) for n in notes)}/{len(notes)}; sentence MP3: {sum(bool(n['Sentence_Audio']) for n in notes)}/{len(notes)}; TTS fallback in templates: {'tts da_DK' in model['tmpls'][0]['afmt']}")
nfc = [n['Key'] for n in notes if any(unicodedata.normalize('NFC', v) != v for v in n.values())]
out.append(f"non-NFC text: {nfc or 'none'}")
tgt = [n['Key'] for n in notes if n['Target_Form'].split()[0].lower() not in n['Example_DA'].lower()]
out.append(f"cloze target not found in sentence: {tgt or 'none'}")
st = collections.Counter(n['IPA_Status'] for n in notes); out.append(f"IPA status: {dict(st)}")
rows = list(csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t')); out.append(f"TSV rows: {len(rows)} (UTF-8 OK)")
ext = [m for m in json.dumps(model) if False]; out.append(f"external script/URL in templates: {bool(re.search(r'<script|https?://', json.dumps(model['tmpls'])))}")
print("\n".join(out))
