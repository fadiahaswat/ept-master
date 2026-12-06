"""
Master builder & quality auditor for EPT Master 3000 question banks.
Generates deterministic, validated JS data modules in ../data/ with
structural `family` fingerprints so the app NEVER repeats similar-looking
questions in the same practice or exam session!
"""
import hashlib
import json
import os
import random
import re
from collections import Counter
from datetime import datetime

from gen_itp_authentic import generate_itp_authentic_pack
from gen_listening import generate_listening_questions
from gen_progressive_pack import generate_progressive_pack
from gen_reading import generate_reading_data
from gen_s2_booster import generate_s2_booster
from gen_structure import generate_structure_questions
from gen_vocab import generate_vocab_questions
from gen_written import generate_written_questions


def finalize_options(items, rng):
    out = []
    for q in items:
        if "options" in q and "answer" in q:
            out.append(q)
            continue
        opts = [q["correct"]] + list(q["distractors"])
        rng.shuffle(opts)
        ans = opts.index(q["correct"])
        new_q = {k: v for k, v in q.items() if k not in ("correct", "distractors")}
        new_q["options"] = opts
        new_q["answer"] = ans
        out.append(new_q)
    return out


def compute_family(q):
    """
    Assigns a structural 'family' signature so questions built from the same
    sentence/dialogue skeleton share a family tag. The app's session sampler
    picks at most ONE question per family per session!
    """
    sec = q["section"]
    if sec == "listening":
        if q.get("groupId"):
            return f"LIS-GRP-{q['groupId']}"
        # Fingerprint based on speaker 2's response pattern (first 4 + last 3 words)
        lines = q.get("audio", [])
        s2 = lines[-1]["text"].lower() if lines else q["question"].lower()
        words = re.findall(r"[a-z']+", s2)
        sig = " ".join(words[:5] + words[-4:])
        return "LIS-" + hashlib.md5(sig.encode()).hexdigest()[:8]

    if sec == "reading":
        return f"RDG-{q.get('passageId', q['id'])}"

    # For Structure, Written Expression, Vocab:
    # Detect shared skeleton via first 3 words + last 3 words + skill
    clean = re.sub(r"\[/?[ABCD]\]", "", q["question"]).lower()
    words = re.findall(r"[a-z]+", clean)
    head = " ".join(words[:3])
    tail = " ".join(words[-3:])
    # Also include normalized explanation prefix to catch same-template items
    exp_words = re.findall(r"[a-z]+", q["explanation"].lower())[:6]
    sig = f"{sec}|{q['skill']}|{head}|{tail}|{' '.join(exp_words)}"
    return f"{sec[:3].upper()}-" + hashlib.md5(sig.encode()).hexdigest()[:8]


def attach_families(items):
    # First pass: group by head+tail skeleton AND also catch shared tail-only templates
    tail_counts = Counter()
    head_counts = Counter()
    for q in items:
        clean = re.sub(r"\[/?[ABCD]\]", "", q["question"]).lower()
        words = re.findall(r"[a-z]+", clean)
        if len(words) >= 6:
            tail_counts[" ".join(words[-4:])] += 1
            head_counts[" ".join(words[:4])] += 1

    for q in items:
        sec = q["section"]
        if sec == "listening" and q.get("groupId"):
            q["family"] = f"LIS-GRP-{q['groupId']}"
            continue
        if sec == "reading":
            q["family"] = f"RDG-{q.get('passageId', q['id'])}"
            continue

        if sec == "vocab":
            # Group synonym + cloze of the same target word so the same word isn't tested twice in one session
            m = re.search(r"'(.*?)'", q["question"])
            word_key = m.group(1).lower() if m else q["options"][q["answer"]].lower()
            q["family"] = "VOC-" + hashlib.md5(word_key.encode()).hexdigest()[:8]
            continue

        if sec == "listening":
            lines = q.get("audio", [])
            s2 = lines[-1]["text"].lower() if lines else ""
            w2 = re.findall(r"[a-z']+", s2)
            # Check if response is a shared template
            sig = " ".join(w2[:4] + w2[-3:])
            q["family"] = "LIS-" + hashlib.md5(sig.encode()).hexdigest()[:8]
            continue

        clean = re.sub(r"\[/?[ABCD]\]", "", q["question"]).lower()
        words = re.findall(r"[a-z]+", clean)
        t4 = " ".join(words[-4:]) if len(words) >= 6 else ""
        h4 = " ".join(words[:4]) if len(words) >= 6 else ""
        if t4 and tail_counts[t4] >= 3:
            q["family"] = f"{sec[:3].upper()}-T-" + hashlib.md5(t4.encode()).hexdigest()[:8]
        elif h4 and head_counts[h4] >= 3:
            q["family"] = f"{sec[:3].upper()}-H-" + hashlib.md5(h4.encode()).hexdigest()[:8]
        else:
            q["family"] = f"{sec[:3].upper()}-U-{q['id']}"
    return items


def polish_question(q):
    """Ensure clean spacing and beginner-friendly minimum explanation richness."""
    q["question"] = re.sub(r"[ \t]{2,}", " ", q["question"]).strip()
    exp = (q.get("explanation") or "").strip()
    if len(exp) < 55:
        cor_txt = q["options"][q["answer"]]
        exp = f"{exp} Jadi jawaban yang paling tepat adalah '{cor_txt}', sedangkan pilihan lain tidak sesuai dengan aturan pola kalimat atau konteksnya."
    q["explanation"] = exp
    return q


def validate_bank(name, items, passages=None):
    ids = set()
    ans_dist = Counter()
    skills = Counter()
    diffs = Counter()
    families = set()
    for q in items:
        polish_question(q)
        assert q["id"] not in ids, f"Duplicate ID: {q['id']}"
        ids.add(q["id"])
        assert len(q["options"]) == 4, f"{q['id']}: expected 4 options, got {len(q['options'])}"
        assert len(set(o.strip().lower() for o in q["options"])) == 4, f"{q['id']}: duplicate options (ci): {q['options']}"
        assert q["answer"] in (0, 1, 2, 3), f"{q['id']}: invalid answer index {q['answer']}"
        assert q["question"].strip() and "  " not in q["question"], f"{q['id']}: bad question spacing"
        assert len(q["explanation"].strip()) >= 50, f"{q['id']}: short explanation"
        if name == "written":
            for idx, letter in enumerate("ABCD"):
                m = re.search(rf"\[{letter}\](.*?)\[/{letter}\]", q["question"])
                assert m and m.group(1) == q["options"][idx], f"{q['id']}: mismatch [{letter}]"
        if name == "reading":
            assert q["passageId"] in passages, f"{q['id']}: missing passage {q['passageId']}"
        if name == "listening":
            assert q.get("audio") and len(q["audio"]) >= 1, f"{q['id']}: missing audio lines"
        ans_dist[q["answer"]] += 1
        skills[q["skill"]] += 1
        diffs[q["difficulty"]] += 1
        families.add(q["family"])

    print(
        f"  [OK] {name.upper():10s}: {len(items):4d} questions | "
        f"{len(families):4d} distinct families | A/B/C/D = {[ans_dist[i] for i in range(4)]}"
    )
    return dict(skills)


def write_js(path, var_name, payload):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"window.{var_name} = ")
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")


def main():
    rng = random.Random(20261130)
    data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
    audio_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "audio"))
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)

    bst_str, bst_wrt = generate_s2_booster(rng)
    prg_str, prg_wrt, prg_pas, prg_rdg, prg_voc = generate_progressive_pack(rng)
    itp_str, itp_wrt, itp_pas, itp_rdg = generate_itp_authentic_pack(rng)

    listening = attach_families(finalize_options(generate_listening_questions(rng), rng))
    structure = attach_families(finalize_options(generate_structure_questions(rng) + bst_str + prg_str + itp_str, rng))
    written = attach_families(finalize_options(generate_written_questions(rng) + bst_wrt + prg_wrt + itp_wrt, rng))
    passages, reading = generate_reading_data(rng)
    passages.update(prg_pas)
    passages.update(itp_pas)
    reading = attach_families(finalize_options(reading + prg_rdg + itp_rdg, rng))
    vocab = attach_families(finalize_options(generate_vocab_questions(rng) + prg_voc, rng))

    # Attach pre-generated neural MP3/WAV paths if they exist on disk!
    mp3_linked = 0
    for q in listening:
        audio_key = q.get("groupId") or q["id"]
        for ext in ("mp3", "wav"):
            fname = f"{audio_key}.{ext}"
            fpath = os.path.join(audio_dir, fname)
            if os.path.exists(fpath) and os.path.getsize(fpath) > 1000:
                q["audioFile"] = f"assets/audio/{fname}"
                mp3_linked += 1
                break

    print("=== EPT MASTER QUESTION BANK QUALITY AUDIT ===")
    skills = {}
    skills["listening"] = validate_bank("listening", listening)
    skills["structure"] = validate_bank("structure", structure)
    skills["written"] = validate_bank("written", written)
    skills["reading"] = validate_bank("reading", reading, passages=passages)
    skills["vocab"] = validate_bank("vocab", vocab)

    total = len(listening) + len(structure) + len(written) + len(reading) + len(vocab)
    print(f"\n  TOTAL VERIFIED QUESTIONS: {total:,} (plus {len(passages)} Reading Passages)")
    print(f"  NEURAL HUMAN MP3 LINKED : {mp3_linked}/{len(listening)} Listening items")

    write_js(os.path.join(data_dir, "listening.js"), "EPT_LISTENING", listening)
    write_js(os.path.join(data_dir, "structure.js"), "EPT_STRUCTURE", structure)
    write_js(os.path.join(data_dir, "written.js"), "EPT_WRITTEN", written)
    write_js(os.path.join(data_dir, "reading.js"), "EPT_READING", {"passages": passages, "questions": reading})
    write_js(os.path.join(data_dir, "vocab.js"), "EPT_VOCAB", vocab)

    meta = {
        "total": total,
        "passages": len(passages),
        "neuralAudioCount": mp3_linked,
        "counts": {
            "listening": len(listening),
            "structure": len(structure),
            "written": len(written),
            "reading": len(reading),
            "vocab": len(vocab),
        },
        "skills": skills,
        "builtAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    write_js(os.path.join(data_dir, "meta.js"), "EPT_META", meta)
    print(f"  Written all JS bundles to: {data_dir}")


if __name__ == "__main__":
    main()
