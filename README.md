# Dansk A2–B2 Anki deck

丹麦语 A2–B2 Anki 牌组。The deck is built in blocks: A2 (800), then B1 (1200), then B2 (1000). Each block is a separate .apkg that lands in the same deck `Dansk A2–B2`, so you can import them one by one.

分级构建：A2 → B1 → B2，每级一个 .apkg，导入后都进同一个牌组。

## Status 进度

| File | Notes | Cards |
|---|---|---|
| `dist/Dansk_A2-B2.apkg` (full deck) | 2,123 (A2 800, B1 728, B2 595) | 6,369 |

Built from DDO (via ankidkdeck), DSL frequency data and hand-written A2 entries. See `QUALITY_REPORT.md`.

**Full deck with sentence audio:** double-click `Make_full_with_audio.bat` (15–30 min), then import `dist\Dansk_A2-B2.apkg`. If you already imported the A2 or pilot deck, notes update in place and keep their review history.

## GitHub

DDO content (meanings, examples, recordings) is personal-use only. `.gitignore` keeps it out: `work/entries_*.json`, `work/ddo.json`, `work/tr_cache.json`, `media*/`, `dist/`, `sources/`. What can be published: the code (`build.py`, `add_audio.py`, `etl/`, `tools/`), my hand-written entries (`src/`), `work/gen_cache.json` (my example sentences) and the docs. Credit DSL (dsl.dk) if you mention its frequency list. Anyone cloning the repo rebuilds the deck from their own copy of the ankidkdeck release.

## Use it now (built-in voice) 马上使用

1. **iPhone:** open `Dansk_A2.apkg` from the Claude app or Files > Share > **AnkiMobile**. **Desktop:** double-click it, or File > Import.
2. Download the Danish voice on iPhone: Settings > Accessibility > Read & Speak (Spoken Content) > Voices > Danish > **Sara (Enhanced)**.
3. Deck options: turn on **Bury new siblings** and **Bury review siblings**; 10–15 new cards/day.

Every audio button works straight away with the phone's Danish voice.

## Add neural audio (Windows, one double-click) 加入神经语音

In `Documents\Dansk-Anki` double-click **`Make_A2_with_audio.bat`**. It installs two Python packages, generates 1,600 MP3s with the Danish neural voice (da-DK-ChristelNeural), and rebuilds `dist\Dansk_A2.apkg` with the audio inside. Takes roughly 5–15 minutes.

Then import the new `Dansk_A2.apkg` again (desktop, then sync to phone, or share it to AnkiMobile). Anki updates the existing notes: **your review history is kept**, and the cards switch from the phone voice to the MP3s automatically.

If a few files fail (network hiccup), run the .bat again; it only fetches what's missing.

在 `Documents\Dansk-Anki` 里双击 `Make_A2_with_audio.bat`，几分钟后生成带音频的新 `Dansk_A2.apkg`，重新导入即可，复习记录保留。

## Card types 卡片类型

1. **Recognition 认读:** Danish → meanings, IPA, audio, forms, collocations, example.
2. **Listening 听辨:** audio only → spelling, meaning, IPA, example.
3. **Production 产出:** Chinese meaning + gapped sentence → Danish form.

To phase them in instead, build with `--no-listening --no-production`, then later switch on per note: Browser > Find and Replace in field `Enable_Listening` (regex `^$` → `y`).

## Tags

`cefr::A2`, `pos::verb`, `topic::housing`, `register::spoken`, `pron::stod`, `pron::blodt-d`, `pron::vocalised-r`, `pron::silent-letter`, `pron::reduction`, `pron::non-initial-stress`, `qa::ipa-unverified`. Useful filtered decks: `tag:pron::stod`, `tag:topic::public-services`.

## Fields

`Lemma, Key, CEFR, POS, Gender, Meaning_ZH, Meaning_EN, Inflections, IPA, IPA_Status, Pronunciation_Note, Collocations, Example_DA, Example_Cloze, Target_Form, Example_ZH, Example_EN, Word_Audio, Sentence_Audio, Register, Source, Enable_Listening, Enable_Production`. `Key` is the permanent note ID; don't change it.

## Rebuilding 重新生成

```
python build.py --levels A2                 # deck with phone-voice fallback
python add_audio.py --levels A2             # MP3s into media/
python build.py --levels A2 --media media   # deck with MP3s
```
Data lives in `src/batches/*.txt` (one entry per line, format described in `src/entries_all.py`) and `src/entries_pilot.py`. Model, deck IDs and note GUIDs are fixed, so re-imports update in place.

## Sources

- Dictionary data: Den Danske Ordbog via ankidkdeck v2.0 (github.com/iskoldt-X/ankidkdeck): meanings, IPA, inflections, examples, word recordings. Personal use only.
- Frequency and levels: DSL freq-30k lemma list (dsl.dk, DSL open licence); A2 selection also used OpenSubtitles 2018 (hermitdave/FrequencyWords).
- IPA cross-check: WikiPron (Wiktionary), July 2026 snapshot. Den Danske Ordbog was not reachable from the build environment.
- CEFR: approximate teaching judgement, not an official list.
- Examples and translations: original, reviewed by Claude.
- Audio: Microsoft Edge neural TTS via `edge-tts` (free, unofficial; personal study use), or the device's own Danish voice.
