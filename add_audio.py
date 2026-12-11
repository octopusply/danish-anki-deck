#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate da-DK neural TTS MP3s for every entry, then rebuild the deck.

Run on your own computer (needs internet):
    pip install edge-tts genanki
    python add_audio.py --levels A2     # all missing files for A2
    python add_audio.py --voice da-DK-JeppeNeural --force
    python build.py --media media       # embeds the MP3s into the .apkg

edge-tts calls Microsoft Edge's read-aloud service. It is free but unofficial;
use it for personal study. For an official route, Azure Speech (free tier
~500k characters/month) has the same da-DK voices (ChristelNeural, JeppeNeural).
"""
import argparse, asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import load_entries, media_names, split_example

try:
    import edge_tts
except ImportError:
    sys.exit("pip install edge-tts")


async def synth(text, path, voice, rate):
    tmp = path + ".part"
    await edge_tts.Communicate(text, voice, rate=rate).save(tmp)
    if os.path.getsize(tmp) < 1000:
        os.remove(tmp); raise RuntimeError("empty audio")
    os.replace(tmp, path)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entries", default="src/entries_all.py")
    ap.add_argument("--levels", default="A2,B1,B2")
    ap.add_argument("--media", default="media")
    ap.add_argument("--voice", default="da-DK-ChristelNeural")
    ap.add_argument("--word-rate", default="-10%")
    ap.add_argument("--sentence-rate", default="+0%")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.media, exist_ok=True)
    todo = [e for e in load_entries(a.entries) if e["cefr"] in a.levels.split(",")]
    jobs = []
    for e in todo:
        plain, _, _ = split_example(e["ex"])
        wname, sname = media_names(e["key"])
        for text, name, rate in ((e["lemma"], wname, a.word_rate), (plain, sname, a.sentence_rate)):
            path = os.path.join(a.media, name)
            if os.path.exists(path) and os.path.getsize(path) > 1000 and not a.force:
                continue
            jobs.append((e["key"], text, path, rate))
    print(f"{len(jobs)} files to generate")
    sem = asyncio.Semaphore(2)
    stats = {"ok": 0, "fail": 0, "streak": 0}

    async def one(key, text, path, rate):
        async with sem:
            if stats["streak"] >= 15:
                return
            err = None
            for wait in (5, 20, 60):
                try:
                    await synth(text, path, a.voice, rate)
                    stats["ok"] += 1; stats["streak"] = 0
                    if stats["ok"] % 100 == 0: print(f"  {stats['ok']}/{len(jobs)}")
                    await asyncio.sleep(0.4)
                    return
                except Exception as ex:
                    err = ex; await asyncio.sleep(wait)
            stats["fail"] += 1; stats["streak"] += 1
            print(f"FAIL {key}: {str(err)[:80]}")
            if stats["streak"] == 15:
                print("\nThe voice service is blocking requests right now. Stopping.")
                print("Wait about an hour, then run the .bat again; finished files are kept.")

    await asyncio.gather(*(one(*j) for j in jobs))
    ok, fail, skip = stats["ok"], stats["fail"], 0
    print(f"generated={ok} failed={fail}" + ("  -> run again to retry the failed ones" if fail else ""))


if __name__ == "__main__":
    asyncio.run(main())
