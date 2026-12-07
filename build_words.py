#!/usr/bin/env python3
"""Build words.json from the category modules. Validate counts and fields."""
from __future__ import annotations
import json
import re
from collections import Counter
from pathlib import Path

from cards_formal import formal
from cards_bio import bio
from cards_food import food
from pronunciations import PRON
from form_slips import FORM_SLIPS

ROOT = Path(__file__).resolve().parent
DROP_FORMAL = {"formal-therefore", "formal-widespread", "formal-sustain"}

REQUIRED = ("id", "word", "category", "source", "definition", "example", "collocation", "family", "hint")
US_SPELL = re.compile(
    r"\b(?!size\b)(?!sized\b)(\w*ization|\w+ize[ds]?|\w+izing|colors?|titer|hemolysis|hemolytic|leukocyte|glycemic|analyze|analyzed|analyzing|emphasize|emphasized|summarize)\b",
    re.I,
)

def inflect(word: str) -> list[str]:
    """Light English inflections so examples may use a natural family form."""
    w = word.strip()
    if not w or " " in w:
        return [w] if w else []
    out = [w]
    lower = w[0].islower() or w.islower()
    def add(form: str):
        if form and form not in out:
            out.append(form)
    if w.endswith("y") and len(w) > 1 and w[-2] not in "aeiou":
        add(w[:-1] + "ies")
    else:
        add(w + "s")
        if w.endswith(("s", "sh", "ch", "x", "z")):
            add(w + "es")
    if w.endswith("e"):
        add(w + "d")
        add(w[:-1] + "ing")
        add(w + "s")
    elif w.endswith("y") and len(w) > 1 and w[-2] not in "aeiou":
        add(w[:-1] + "ied")
        add(w + "ing")
    else:
        add(w + "ed")
        add(w + "ing")
        if len(w) >= 3 and w[-1] in "bdgmnprt" and w[-2] in "aeiou" and w[-3] not in "aeiou":
            add(w + w[-1] + "ed")
            add(w + w[-1] + "ing")
    if w.endswith("ise"):
        add(w + "s")
        add(w[:-1] + "ing")  # analysing
        add(w + "d")
    return out


def _forms(card: dict) -> list[str]:
    base = [card.get("word") or "", *(card.get("family") or [])]
    extra = []
    for f in base:
        if not f:
            continue
        extra.extend(inflect(f))
        extra.append(f.replace(" ", "-"))
        extra.append(f.replace("-", " "))
        extra.extend(inflect(f.replace(" ", "-")))
        extra.extend(inflect(f.replace("-", " ")))
    uniq = list(dict.fromkeys([f for f in [*base, *extra] if f]))
    uniq.sort(key=len, reverse=True)
    return uniq


def form_in_example(card: dict) -> str | None:
    ex = card.get("example") or ""
    for f in _forms(card):
        m = re.search(r"\b" + re.escape(f) + r"\b", ex, flags=re.I)
        if m:
            return m.group(0)
    return None


def normalise(card: dict) -> dict:
    out = {
        "id": card["id"],
        "word": card["word"],
        "category": card["category"],
        "source": card["source"],
        "definition": card["definition"].strip(),
        "thai": (card.get("thai") or "").strip(),
        "example": card["example"].strip(),
        "collocation": card["collocation"].strip(),
        "family": list(dict.fromkeys(card.get("family") or [card["word"]])),
        "hint": card["hint"].strip(),
        "picture": card.get("picture") or "none",
        "pictureId": card.get("pictureId") or None,
        "informal": (card.get("informal") or "").strip() or None,
        "paraphrase": (card.get("paraphrase") or "").strip() or None,
        "related": card.get("related") or None,
        "familyPrompt": (card.get("familyPrompt") or "").strip() or None,
        "familyAnswer": (card.get("familyAnswer") or "").strip() or None,
    }
    accepted = [str(a).strip() for a in (card.get("accepted") or []) if str(a).strip()]
    if accepted:
        out["accepted"] = list(dict.fromkeys(accepted))
    form_slips = card.get("formSlips") or FORM_SLIPS.get(out["id"]) or {}
    if form_slips:
        cleaned = {}
        for form, expl in form_slips.items():
            form = str(form).strip()
            expl = str(expl).strip()
            if form and expl:
                cleaned[form] = expl
        if cleaned:
            out["formSlips"] = cleaned
    if out["category"] == "formal":
        out["picture"] = "none"
        out["pictureId"] = None
        if not out["informal"]:
            raise ValueError(f"{out['id']} missing informal")
    if out["picture"] == "none":
        out["pictureId"] = None
    elif not out["pictureId"]:
        raise ValueError(f"{out['id']} has picture flag but no pictureId")
    form = form_in_example(out)
    out["clozeAnswer"] = form or out["word"]
    if out["id"] not in PRON:
        raise ValueError(f"{out['id']} missing pronunciation")
    out["pronunciation"] = PRON[out["id"]]
    return out


def spell_flags(card: dict) -> list[str]:
    flags = []
    blob = " ".join(
        [
            card["word"],
            card["definition"],
            card["example"],
            card["collocation"],
            " ".join(card["family"]),
            card.get("familyPrompt") or "",
            card.get("familyAnswer") or "",
            card.get("informal") or "",
            card.get("paraphrase") or "",
        ]
    )
    for m in US_SPELL.finditer(blob):
        w = m.group(0)
        # 'size' etc. should not match; regex requires ization/ize
        flags.append(f"{card['id']}: American-looking form {w!r}")
    return flags


def main() -> None:
    formal_cards = [c for c in formal() if c["id"] not in DROP_FORMAL]
    all_cards = [normalise(c) for c in formal_cards + bio() + food()]

    ids = [c["id"] for c in all_cards]
    words = [c["word"] for c in all_cards]
    if len(ids) != len(set(ids)):
        raise SystemExit(f"duplicate ids: { [i for i,n in Counter(ids).items() if n>1] }")
    if len(words) != len(set(words)):
        raise SystemExit(f"duplicate words: { [i for i,n in Counter(words).items() if n>1] }")

    by_cat = Counter(c["category"] for c in all_cards)
    by_src = Counter(c["source"] for c in all_cards)
    print("counts by category:", dict(by_cat))
    print("counts by source:", dict(by_src))
    print("total:", len(all_cards))

    assert 80 <= by_cat["formal"] <= 100, by_cat["formal"]
    assert 60 <= by_cat["bio"] <= 80, by_cat["bio"]
    assert 30 <= by_cat["food"] <= 40, by_cat["food"]
    assert 170 <= len(all_cards) <= 220

    sample = [
        "inoculum", "virulence", "cytokine", "opsonisation", "transpiration",
        "denaturation", "bioavailability", "Maillard reaction", "gelatinisation", "water activity",
    ]
    have = {c["word"] for c in all_cards}
    missing_sample = [w for w in sample if w not in have]
    if missing_sample:
        raise SystemExit(f"missing approved sample words: {missing_sample}")

    flags = []
    for c in all_cards:
        flags.extend(spell_flags(c))
        if not c["definition"].endswith("."):
            flags.append(f"{c['id']}: definition should be one sentence ending in a full stop")
        if not form_in_example(c):
            flags.append(f"{c['id']}: word (or a family form) not found in example")
        if c["category"] == "formal" and c["picture"] != "none":
            flags.append(f"{c['id']}: formal card must not have a picture")
    if flags:
        print("VALIDATION WARNINGS / ERRORS:")
        for f in flags:
            print(" -", f)
        # Treat American spelling and missing word-in-example as errors
        raise SystemExit(f"{len(flags)} validation issues")

    payload = {
        "version": 1,
        "updated": "2026-11-30",
        "categories": ["formal", "bio", "food"],
        "words": all_cards,
    }
    out = ROOT / "words.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", out, "bytes", out.stat().st_size)


if __name__ == "__main__":
    main()
