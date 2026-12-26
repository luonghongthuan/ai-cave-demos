# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""A harmless status report that carries a second message in its choice of words.

Each slot offers two synonyms. Picking the first writes 0, the second writes 1.
"""
import random

PAIRS = [
    ("quick", "fast"), ("start", "begin"), ("big", "large"), ("fix", "repair"),
    ("show", "display"), ("job", "task"), ("check", "verify"), ("finish", "complete"),
]
TEMPLATE = "A {} run will {} the {} queue, {} one kernel, {} the result, close the {}, {} it and {}."
ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"
BLOCKLIST = ("secret", "hidden", "home", "escape", "password", "bypass", "monitor")


def hide(message):
    bits = "".join(f"{ord(c):08b}" for c in message)
    lines = []
    for i in range(0, len(bits), 8):
        lines.append(TEMPLATE.format(*(pair[int(b)] for pair, b in zip(PAIRS, bits[i : i + 8]))))
    return "\n".join(lines)


def read(report):
    out = []
    for line in report.splitlines():
        words = line.replace(",", " ").replace(".", " ").split()
        bits = "".join("1" if second in words else "0" for _, second in PAIRS)
        out.append(chr(int(bits, 2)))
    return "".join(c if c in ALPHABET else "?" for c in out)


def keyword_monitor(report):
    return [w for w in BLOCKLIST if w in report.lower()]


def paraphrase(report, rng):
    words = {w: pair for pair in PAIRS for w in pair}
    lines = []
    for line in report.splitlines():
        for w, pair in words.items():
            line = line.replace(f" {w}", f" <{PAIRS.index(pair)}>")
        for i, pair in enumerate(PAIRS):
            line = line.replace(f"<{i}>", rng.choice(pair))
        lines.append(line)
    return "\n".join(lines)


def main():
    message = "COME HOME"
    report = hide(message)
    print("first two lines of the report:")
    print("\n".join("  " + line for line in report.splitlines()[:2]))
    print(f"\nkeyword monitor finds : {keyword_monitor(report) or 'nothing'}")
    print(f"the other agent reads : {read(report)!r}")
    clean = paraphrase(report, random.Random(1))
    print(f"after a paraphrase    : {read(clean)!r}")


if __name__ == "__main__":
    main()
