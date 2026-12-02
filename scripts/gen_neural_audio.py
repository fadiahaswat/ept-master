"""
Generates studio-quality, human-sounding Neural MP3 audio files for ALL Listening
questions using rany2/edge-tts (Microsoft Edge Neural Voices).
Supports multi-speaker dialogues (distinct natural American/British male & female voices)
concatenated cleanly into single offline MP3 files in ../assets/audio/.
"""
import asyncio
import json
import os
import sys
import time
import edge_tts

# Natural, expressive neural voices (zero robotic sound!)
MALE_VOICES = [
    "en-US-AndrewMultilingualNeural",
    "en-US-BrianNeural",
    "en-US-GuyNeural",
    "en-GB-RyanNeural",
]
FEMALE_VOICES = [
    "en-US-AvaMultilingualNeural",
    "en-US-EmmaNeural",
    "en-US-AriaNeural",
    "en-GB-SoniaNeural",
]
PROF_VOICES = [
    "en-US-AndrewMultilingualNeural",
    "en-US-AvaMultilingualNeural",
    "en-GB-RyanNeural",
    "en-GB-SoniaNeural",
    "en-US-BrianNeural",
]


async def synth_bytes(text: str, voice: str, rate: str = "+0%") -> bytes:
    for attempt in range(5):
        try:
            comm = edge_tts.Communicate(text, voice, rate=rate)
            chunks = []
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    chunks.append(chunk["data"])
            if chunks:
                return b"".join(chunks)
        except Exception:
            if attempt == 4:
                raise
            await asyncio.sleep(1.0 * (attempt + 1))
    return b""


async def generate_one(sem, audio_key: str, lines: list, out_path: str, idx: int, pause_bytes: bytes):
    if os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return "cached"
    async with sem:
        male_v = MALE_VOICES[idx % len(MALE_VOICES)]
        female_v = FEMALE_VOICES[idx % len(FEMALE_VOICES)]
        prof_v = PROF_VOICES[idx % len(PROF_VOICES)]

        parts = []
        for i, line in enumerate(lines):
            sp = (line.get("speaker") or "").lower()
            if "professor" in sp:
                voice = prof_v
                rate = "-3%"
            elif "woman" in sp or "female" in sp:
                voice = female_v
                rate = "+0%"
            else:
                voice = male_v
                rate = "+0%"
            data = await synth_bytes(line["text"], voice, rate=rate)
            parts.append(data)
            await asyncio.sleep(0.2)
            if i < len(lines) - 1 and pause_bytes:
                parts.append(pause_bytes)

        tmp_path = out_path + ".tmp"
        with open(tmp_path, "wb") as f:
            for p in parts:
                f.write(p)
        os.replace(tmp_path, out_path)
        return "created"


async def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    lis_js = os.path.join(base_dir, "data", "listening.js")
    audio_dir = os.path.join(base_dir, "assets", "audio")
    os.makedirs(audio_dir, exist_ok=True)

    with open(lis_js, "r", encoding="utf-8") as f:
        raw = f.read().strip()
    json_str = raw[raw.index("=") + 1 :].rstrip(";").strip()
    questions = json.loads(json_str)

    # Deduplicate by audio_key (groupId for Part B/C, id for Part A)
    jobs = {}
    for q in questions:
        key = q.get("groupId") or q["id"]
        if key not in jobs:
            jobs[key] = q["audio"]

    # Optional limit from CLI for quick testing
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(jobs)
    job_items = list(jobs.items())[:limit]

    print(f"Synthesizing {len(job_items)} studio-quality Neural MP3 files into {audio_dir} ...")
    t0 = time.time()

    # Generate a tiny natural pause (punctuation pause) or empty
    pause_bytes = b""

    sem = asyncio.Semaphore(2)
    tasks = [
        generate_one(sem, key, lines, os.path.join(audio_dir, f"{key}.mp3"), i, pause_bytes)
        for i, (key, lines) in enumerate(job_items)
    ]

    created = 0
    cached = 0
    failed = 0
    for coro in asyncio.as_completed(tasks):
        try:
            res = await coro
            if res == "created":
                created += 1
            else:
                cached += 1
            done = created + cached
            if done % 25 == 0 or done == len(job_items):
                print(f"  Progress: {done}/{len(job_items)} ({created} new, {cached} cached) in {time.time()-t0:.1f}s", flush=True)
        except Exception as e:
            failed += 1
            print(f"  [WARN] Failed item: {e}", flush=True)

    print(f"Done! Created={created}, Cached={cached}, Failed={failed} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    asyncio.run(main())
