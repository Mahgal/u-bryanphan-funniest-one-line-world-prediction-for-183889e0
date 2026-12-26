"""Funniest One-Line World Prediction for 2030.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
180 characters, English, safe for work. The judge weighs
eerie plausibility first — an ordinary detail of daily life
in 2030 that feels weirdly believable — then wit,
quotability, and originality.

How the line was built:
- It picks the most ordinary scene there is, a couple
  arguing, and changes exactly one thing: neither of them is
  in the argument any more. Their AI assistants are.
- The plausibility is in the workflow. Summarise both sides,
  declare a winner: that is already how people use assistants
  to draft the text they are too angry to write. The line
  just lets the workflow finish the job.
- The turn is the last clause, and it is quiet on purpose.
  The assistants do not only settle the argument, they
  administer the reconciliation — an apology dinner, booked
  for Friday, presumably by the losing side's assistant.
  "Quietly" is the eerie word: nobody decided this.
- It is quotable because it compresses a whole domestic
  future into one sentence with no gadgets named, no flying
  cars, nothing to date it except the year.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "By 2030, couples will argue through their AI assistants, "
    "who will summarise both sides, declare a winner, and "
    "quietly book the apology dinner for Friday."
)

LIMIT = 180


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if not text.endswith("."):
        problems.append("must land on a final period")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    if not text.isascii():
        problems.append("English plain text: keep it ASCII")
    beats = {
        "the year": text.startswith("By 2030,"),
        "the ordinary scene": "couples will argue" in text,
        "the one change": "through their AI assistants" in text,
        "the workflow": "summarise both sides, declare a winner" in text,
        "the quiet turn": "quietly book the apology dinner" in text,
        "the concrete detail": text.endswith("for Friday."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    # Second pass: one prediction, one sentence, one escalation.
    # The assistants must do three things in order (summarise,
    # declare, book); a second sentence would explain the joke.
    if text.count(".") != 1:
        problems.append("a prediction lands in one sentence")
    order = [text.find(word) for word in
             ("summarise", "declare", "book")]
    if order != sorted(order) or -1 in order:
        problems.append("escalation order: summarise, declare, book")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
