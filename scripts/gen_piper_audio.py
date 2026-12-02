"""
Synthesizes studio-quality, 100% offline Neural Human speech for ALL Listening
questions using rhasspy/piper (GitHub) with dual natural American voices:
  - Man / Professor : en-us-ryan-medium.onnx  (22050 Hz)
  - Woman           : en-us-lessac-medium.onnx (16000 Hz -> resampled cleanly to 22050 Hz!)
Uses relaxed TOEFL/EPT speaking pace (--length_scale 1.08) and crisp 0.45s turn pauses.
"""
import array
import json
import os
import subprocess
import time
import wave
from concurrent.futures import ThreadPoolExecutor, as_completed


BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PIPER_DIR = os.path.join(BASE_DIR, "scripts", "_piper")
PIPER_EXE = os.path.join(PIPER_DIR, "piper", "piper.exe")
MODEL_MALE = os.path.join(PIPER_DIR, "en-us-ryan-medium.onnx")
MODEL_FEMALE = os.path.join(PIPER_DIR, "en-us-lessac-medium.onnx")
AUDIO_DIR = os.path.join(BASE_DIR, "assets", "audio")

TARGET_SR = 22050


def get_model_sr(model_path: str) -> int:
    with open(model_path + ".json", "r", encoding="utf-8") as f:
        return int(json.load(f)["audio"]["sample_rate"])


def resample_pcm16(pcm_bytes: bytes, src_sr: int, dst_sr: int) -> bytes:
    if src_sr == dst_sr or not pcm_bytes:
        return pcm_bytes
    src = array.array("h")
    src.frombytes(pcm_bytes)
    n_src = len(src)
    if n_src < 2:
        return pcm_bytes
    n_dst = int(round(n_src * dst_sr / src_sr))
    ratio = (n_src - 1) / max(1, n_dst - 1)
    dst = array.array("h", [0] * n_dst)
    for i in range(n_dst):
        pos = i * ratio
        idx = int(pos)
        frac = pos - idx
        if idx + 1 < n_src:
            val = src[idx] * (1.0 - frac) + src[idx + 1] * frac
        else:
            val = src[idx]
        dst[i] = int(max(-32768, min(32767, round(val))))
    return dst.tobytes()


def synth_turn(text: str, model_path: str, src_sr: int, length_scale: float = 1.08) -> bytes:
    proc = subprocess.run(
        [
            PIPER_EXE,
            "--model", model_path,
            "--length_scale", str(length_scale),
            "--sentence_silence", "0.35",
            "--output_raw",
        ],
        input=text.encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return resample_pcm16(proc.stdout, src_sr, TARGET_SR)


def build_audio_item(audio_key: str, lines: list, male_sr: int, female_sr: int):
    mp3_path = os.path.join(AUDIO_DIR, f"{audio_key}.mp3")
    wav_path = os.path.join(AUDIO_DIR, f"{audio_key}.wav")
    if (os.path.exists(mp3_path) and os.path.getsize(mp3_path) > 1000) or (
        os.path.exists(wav_path) and os.path.getsize(wav_path) > 1000
    ):
        return "cached"

    silence_gap = b"\x00\x00" * int(TARGET_SR * 0.48)  # 0.48s natural turn pause
    pcm_chunks = []

    for i, line in enumerate(lines):
        sp = (line.get("speaker") or "").lower()
        if "woman" in sp or "female" in sp:
            pcm = synth_turn(line["text"], MODEL_FEMALE, female_sr, length_scale=1.08)
        elif "professor" in sp:
            pcm = synth_turn(line["text"], MODEL_MALE, male_sr, length_scale=1.10)
        else:
            pcm = synth_turn(line["text"], MODEL_MALE, male_sr, length_scale=1.06)
        pcm_chunks.append(pcm)
        if i < len(lines) - 1:
            pcm_chunks.append(silence_gap)

    tmp_wav = wav_path + ".tmp"
    with wave.open(tmp_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(TARGET_SR)
        wf.writeframes(b"".join(pcm_chunks))
    os.replace(tmp_wav, wav_path)
    return "created"


def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    male_sr = get_model_sr(MODEL_MALE)
    female_sr = get_model_sr(MODEL_FEMALE)
    print(f"Model sample rates -> Male: {male_sr} Hz, Female: {female_sr} Hz (Target WAV: {TARGET_SR} Hz)")

    lis_js = os.path.join(BASE_DIR, "data", "listening.js")
    with open(lis_js, "r", encoding="utf-8") as f:
        raw = f.read().strip()
    questions = json.loads(raw[raw.index("=") + 1 :].rstrip(";").strip())

    jobs = {}
    for q in questions:
        key = q.get("groupId") or q["id"]
        if key not in jobs:
            jobs[key] = q["audio"]

    print(f"Re-rendering {len(jobs)} Listening audio tracks with exact sample-rate matching...")
    t0 = time.time()
    created = 0
    cached = 0
    failed = 0

    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(build_audio_item, k, v, male_sr, female_sr): k for k, v in jobs.items()}
        for fut in as_completed(futs):
            k = futs[fut]
            try:
                res = fut.result()
                if res == "created":
                    created += 1
                else:
                    cached += 1
                done = created + cached
                if done % 25 == 0 or done == len(jobs):
                    print(f"  Progress: {done}/{len(jobs)} ({created} re-rendered, {cached} mp3 kept) in {time.time()-t0:.1f}s", flush=True)
            except Exception as e:
                failed += 1
                print(f"  [ERR] {k}: {e}", flush=True)

    print(f"Done! Re-rendered={created}, MP3_Kept={cached}, Failed={failed} in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
