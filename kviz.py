#!/usr/bin/env python3
"""Kvíz z otazky.md: ptá se na otázky, míchá pořadí možností a pamatuje si chyby."""
import argparse
import json
import random
import re
import string
import sys
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS_FILE = HERE / "otazky.md"
STATS_FILE = HERE / ".kviz_stats.json"

SECTION_RE = re.compile(r"^## (\d+) (.+)$")
FILE_RE = re.compile(r"^Soubor: `(.+)`$")
QUESTION_RE = re.compile(r"^\*\*(\d+\.\d+)\*\* (.+)$")
OPTION_RE = re.compile(r"^- ([A-Z])\) (.+)$")
SLIDE_RE = re.compile(r"^\*(Slides? .+)\*$")
MARK = " ✅"
BOLD = "\033[1;39m"  # ANSI: tučně, implicitní
BOLD_CYAN = "\033[1;33m"  # ANSI: tučně, azurová
GREEN = "\033[1;32m"  # ANSI: tučně, zelená
RED = "\033[1;31m"  # ANSI: tučně, červená
RESET = "\033[0m"  # ANSI: vrátí výchozí styl terminálu
DONT_KNOW = ("?", "nevim", "nevím")


@dataclass
class Question:
    qid: str
    lecture: str
    pdf: str
    text: str
    correct: str
    wrong: list[str]
    slide: str


def parse(path: Path) -> list[Question]:
    questions = []
    lecture = pdf = ""
    current = None  # [qid, text, options, line_no]

    def fail(line_no: int, msg: str):
        sys.exit(f"{path.name}:{line_no}: {msg}")

    for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if m := SECTION_RE.match(line):
            lecture = f"{m[1]} {m[2]}"
        elif m := FILE_RE.match(line):
            pdf = m[1]
        elif m := QUESTION_RE.match(line):
            if current:
                fail(current[3], f"otázka {current[0]} nemá řádek se slidem")
            current = [m[1], m[2], [], no]
        elif m := OPTION_RE.match(line):
            if not current:
                fail(no, "možnost mimo otázku")
            current[2].append((m[1], m[2]))
        elif m := SLIDE_RE.match(line):
            if not current:
                fail(no, "slide mimo otázku")
            qid, text, options, q_no = current
            letters = [letter for letter, _ in options]
            if len(options) < 2 or letters != list(string.ascii_uppercase[:len(options)]):
                fail(q_no, f"otázka {qid} musí mít alespoň 2 možnosti označené A), B), C)… bez mezer")
            texts = [t for _, t in options]
            right = [t for t in texts if t.endswith(MARK)]
            if len(right) != 1:
                fail(q_no, f"otázka {qid} musí mít právě jednu možnost s ✅")
            wrong = [t for t in texts if not t.endswith(MARK)]
            questions.append(Question(qid, lecture, pdf, text,
                                      right[0].removesuffix(MARK), wrong, m[1]))
            current = None
    if current:
        fail(current[3], f"otázka {current[0]} nemá řádek se slidem")
    return questions


def load_stats() -> dict:
    if STATS_FILE.exists():
        return json.loads(STATS_FILE.read_text(encoding="utf-8"))
    return {}


def save_stats(stats: dict) -> None:
    STATS_FILE.write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")


def ask(q: Question, index: int, total: int) -> bool | None:
    """Vrátí True/False podle odpovědi, None při ukončení."""
    options = [q.correct, *q.wrong]
    random.shuffle(options)
    keys = string.ascii_lowercase[:len(options)]
    print("")
    print(f"{BOLD}[{index}/{total}]  {q.qid}  ({q.lecture}){RESET}")
    print(f"{BOLD_CYAN}{q.text}{RESET}")
    for key, text in zip(keys, options):
        print(f"  {key}) {text}")
    while True:
        try:
            answer = input("> ").strip().lower()
        except EOFError:
            return None
        if answer == "q":
            return None
        if answer in DONT_KNOW:
            print(f"  {RED}\"?\" započteno jako chyba{RESET}")
            print(f"  správně: {BOLD}{q.correct}{RESET}")
            print(f"  {q.slide} · {q.pdf}")
            return False
        if len(answer) == 1 and answer in keys:
            break
        print(f"  {' / '.join(keys)}, ? (nevím), nebo q pro konec")
    ok = options[keys.index(answer)] == q.correct
    if ok:
        print(f"{GREEN}  ✔ správně{RESET}")
    else:
        print(f"{RED}  ✘ chybně{RESET}")
        print(f"  správně: {BOLD}{q.correct}{RESET}")
    print(f"  {q.slide} · {q.pdf}")
    return ok


def overview(questions: list[Question], stats: dict) -> None:
    lectures: dict[str, list[Question]] = {}
    for q in questions:
        lectures.setdefault(q.lecture, []).append(q)
    print(f"{'přednáška':<45} zodp.  naposled OK")
    for lecture, qs in lectures.items():
        seen = [stats[q.qid] for q in qs if q.qid in stats]
        ok = sum(s["last"] == "ok" for s in seen)
        print(f"{lecture[:44]:<45} {len(seen):>3}/{len(qs):<3} {ok:>3}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-p", "--prednaska", nargs="+", metavar="ČÍSLO",
                        help="jen otázky z daných přednášek, např. -p 3 5")
    parser.add_argument("-n", "--pocet", type=int, help="počet otázek (výchozí: všechny vybrané)")
    parser.add_argument("-x", "--chyby", action="store_true",
                        help="jen otázky, na které jsi naposledy odpověděl špatně")
    parser.add_argument("-u", "--nove", action="store_true", help="jen otázky, které ještě nepadly")
    parser.add_argument("--prehled", action="store_true", help="vypíše úspěšnost po přednáškách a skončí")
    args, unknown = parser.parse_known_args()
    if unknown:
        print(f"neznámé argumenty: {' '.join(unknown)}", file=sys.stderr)
        parser.print_help(sys.stderr)
        sys.exit(2)

    questions = parse(QUESTIONS_FILE)
    stats = load_stats()
    if args.prehled:
        overview(questions, stats)
        return

    if args.prednaska:
        wanted = {p.zfill(2) for p in args.prednaska}
        questions = [q for q in questions if q.lecture[:2] in wanted]
    if args.chyby:
        questions = [q for q in questions if stats.get(q.qid, {}).get("last") == "bad"]
    if args.nove:
        questions = [q for q in questions if q.qid not in stats]
    random.shuffle(questions)
    if args.pocet:
        questions = questions[:args.pocet]
    if not questions:
        sys.exit("Žádné otázky neodpovídají výběru.")

    print(f"{len(questions)} otázek, odpovídej písmenem možnosti, ? = nevím (chyba), q = konec")
    mistakes = []
    answered = 0
    for i, q in enumerate(questions, 1):
        ok = ask(q, i, len(questions))
        if ok is None:
            break
        answered += 1
        record = stats.setdefault(q.qid, {"ok": 0, "bad": 0})
        record["ok" if ok else "bad"] += 1
        record["last"] = "ok" if ok else "bad"
        if not ok:
            mistakes.append(q)
        save_stats(stats)

    print(f"\nSkóre: {answered - len(mistakes)}/{answered}")
    if mistakes:
        print("Chyby:")
        for q in mistakes:
            print(f"  {q.qid} {q.text}  ({q.slide}, {q.pdf})")


if __name__ == "__main__":
    main()
