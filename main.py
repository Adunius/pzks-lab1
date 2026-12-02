"""Консольний інтерфейс аналізатора (ЛР 1, ПЗКС).

    python main.py                 - інтерактивний режим (порожній рядок - вихід)
    python main.py "a+(b"          - аналіз одного виразу
    python main.py -f tests.txt    - аналіз виразів з файлу (по одному в рядку)
    --trace                        - показати кроки автомата
"""
import sys
from analyzer import analyze, mark_line


def show(expr, trace=False):
    res = analyze(expr)
    if res.ok:
        print(f"[expr]  {expr}")
        print("Помилок не знайдено\n")
        return res
    for line in mark_line(res):
        print(line)
    print()
    for n, i in enumerate(res.issues, 1):
        print(f"{n:>2}. {i}")
    if trace:
        print("\nКроки автомата (стан | вхід | клас -> наступний стан):")
        for st, lab, cls, nxt, err in res.trace:
            print(f"  {st:5} | {lab:8} | {cls:8} -> {nxt:5} {('! ' + err) if err else ''}")
    print()
    return res


def main(argv):
    trace = "--trace" in argv
    argv = [a for a in argv if a != "--trace"]
    if argv[:1] == ["-f"] and len(argv) > 1:
        with open(argv[1], encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if line.strip():
                    show(line, trace)
    elif argv:
        show(" ".join(argv), trace)
    else:
        print("Введіть арифметичний вираз (порожній рядок - вихід)")
        while True:
            try:
                s = input("> ")
            except EOFError:
                break
            if not s.strip():
                break
            show(s, trace)


if __name__ == "__main__":
    main(sys.argv[1:])
