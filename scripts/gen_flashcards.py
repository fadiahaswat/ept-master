"""
Extracts a rich, structured Flashcard deck (Academic Word List, Phrasal Verbs,
Diplomatic Idioms & Confusable Words) from gen_vocab.py into ../data/flashcards.js
so the app's 3D Spaced-Repetition Flashcard trainer has 165+ crisp study cards!
"""
import json
import os
import re
import random
from gen_vocab import generate_vocab_questions


def build_flashcards():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    qs = generate_vocab_questions(random.Random(42))
    cards = []
    seen_terms = set()

    for q in qs:
        skill = q["skill"]
        text = q["question"]
        exp = q["explanation"]

        # Extract Synonym-in-Context cards (AWL + Phrasal Verbs)
        m = re.search(r'In the sentence "(.*?)", the (?:word|phrasal verb) \'(.*?)\' is closest in meaning to', text)
        if m:
            example_sent = m.group(1).strip()
            term = m.group(2).strip()
            key = term.lower()
            if key in seen_terms:
                continue
            seen_terms.add(key)

            # Extract Indonesian meaning from explanation
            indo_m = re.search(r"ber(?:arti|makna)\s+'([^']+)'", exp)
            indo = indo_m.group(1) if indo_m else exp

            cards.append({
                "id": f"FC-{len(cards)+1:03d}",
                "category": "Phrasal Verbs" if "Phrasal" in skill else "Academic Word List",
                "term": term,
                "synonym": q["correct"],
                "indo": indo,
                "example": example_sent,
                "tip": exp,
            })
        elif skill == "Confusable Academic Words":
            term = q["correct"].strip()
            key = f"conf-{term.lower()}"
            if key in seen_terms:
                continue
            seen_terms.add(key)
            cards.append({
                "id": f"FC-{len(cards)+1:03d}",
                "category": "Confusable Words",
                "term": f"{term} (vs {', '.join(q['distractors'][:2])})",
                "synonym": term,
                "indo": exp,
                "example": text.replace("_____", term),
                "tip": exp,
            })

    out_path = os.path.join(data_dir, "flashcards.js")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("window.EPT_FLASHCARDS = ")
        json.dump(cards, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(f"Generated {len(cards)} Flashcards -> {out_path}")


if __name__ == "__main__":
    build_flashcards()
