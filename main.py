"""What You'd Do With Your Last $100 -- one line, 280 characters at most.

Exactly what the last hundred dollars gets spent on, and why: a
proper dinner with my mother, good food, no phone on the table. The
reason is the turn -- when the money is gone, the evening is the only
thing that keeps paying you back. The program writes the line to
entry.txt under the output directory the harness provides, and
refuses to write anything that breaks the 280-character gate, spans
more than one line, or forgets the $100 and the why.
"""

import os

LIMIT = 280

# Concrete buy, concrete moment, honest reason: dinner, mother,
# phones away, and a return that outlasts the cash.
LINE = (
    "I would spend my last $100 on a proper dinner with my mother "
    "\u2014 good food, no phone on the table \u2014 because when the "
    "money is gone, the evening is the only thing that keeps paying "
    "you back."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line != line.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if "$100" not in line:
        raise SystemExit("entry must name the last $100")
    if "because" not in line.lower():
        raise SystemExit("entry must say why")


def describe(line):
    """One line of diagnostics for the local run: length and subject."""
    words = len(line.split())
    return "entry: %d chars, %d words, subject: last $100" % (
        len(line),
        words,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
