# Quality report: full deck (2026-12-11)

质量报告 · 完整版

## Counts 数量
| Level | Notes | Planned |
|---|---|---|
| A2 | 800 | 800 |
| B1 | 728 | 1200 |
| B2 | 595 | 1000 |
| **Total** | **2123** | 3000 |

Cards: 6369 (Recognition, Listening, Production).

**Why fewer than 3,000:** ankidkdeck has 2,959 distinct lemmas (1,794 of its 4,442 notes are keyed by inflected forms). After removing A1 words, words already in A2, words with no DSL frequency and subtitle-only vocabulary (weapons, crime, slang), about 1288 usable B1/B2 words remain. Adding more would need meanings, IPA and audio from a source other than DDO.

## Sources per field
- **A2 (800) + 35 pilot B1/B2:** written by Claude, reviewed; IPA and word recording replaced with DDO's where DDO has the word (507 entries).
- **B1/B2 DDO entries (1288):** meaning (ZH and EN), IPA, inflections, collocations and word recording from DDO via ankidkdeck v2.0. Example sentence from DDO (364) or written by Claude where DDO's examples were too long, too hard or unsuitable (924). All example translations by Claude.
- **Level:** A2 by teaching judgement; B1/B2 by DSL lemma frequency rank (freq-30k, dsl.dk): top 55% B1, rest B2. Not official CEFR.

## Pronunciation
- IPA from DDO: 1747; assembled from DDO parts for compounds where DDO gives only the second part: 38 (prefix stress from a fixed table, e.g. af- [ˈɑw]); from WikiPron: 10; hand-written (checked against WikiPron where possible): 328.
- 25 compound words were dropped because no full IPA could be found rather than inventing one.
- Word recordings (DDO, real speakers): 1770/2123. The rest, and all example sentences, get Danish neural TTS when you run `Make_full_with_audio.bat`; until then Anki's built-in Danish voice is used.

## Checks (tools/qa.py, all passed)
No duplicate keys or GUIDs; cloze target found in every sentence; Unicode NFC; no unresolved audio references; no external scripts. Nouns with en/et: all except 9 plural-only.

## Known limits
- 489 entries have no collocations (DDO lists none for them).
- Example sentences from DDO are authentic but some are literary or news-style.
- Inflections for about 1% of DDO words came from DSL's full-form list and may include rare variant forms.
- Import into AnkiMobile was not tested by me; the pilot was tested by you in Anki Desktop.

