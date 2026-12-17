"""The One Reply That Ends Any Group-Chat Argument.

Writes one deadpan message (17 words, under the 25-word cap) to
/output/entry.txt for the pairwise judge.

The line works by reframing the fight as already having cost the
group its name: "Former Friends (3)" is a specific, visual gut-punch
everyone in a heated thread instantly recognises, and the closing
offer -- first person to laugh gets to rename it back -- gives every
arguer a face-saving exit that is funnier than winning.

Candidates drafted and scored (ends-chat / funny / relatable /
original / punchy) before picking this one; the field is saturated
with next-typer-hosts, court-adjourned, mom/grandma-enters and
screenshot lines, so all of those angles were rejected up front:
  * "Former Friends (3)" rename        4.5/4.5/5.0/4.5/5.0  <- chosen
  * Dave just needs to scroll up       4.0/4.5/5.0/3.5/4.0
  * cover charge + two-drink minimum   4.0/4.0/3.5/5.0/5.0
  * "as I said" since Tuesday          4.0/4.0/5.0/4.0/4.0
  * state your problem in five words   4.5/3.5/4.5/4.0/4.0
"""

import os

ENTRY = (
    'Careful\u2014someone just renamed this chat "Former Friends (3)". '
    "First person to laugh gets to rename it back."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) <= 25, len(text.split())
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
