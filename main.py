"""Do Not Disturb, Including Me.

A one-line apology for the make.fun bounty asking why someone is late.
The joke rests on a small, very modern piece of self-sabotage: the
phone feature meant to protect your attention ends up protecting the
world from you, and you from your own plans.

Do Not Disturb was designed as a boundary. It silences group chats,
delivery updates, calendar nudges, and the one friend who sends
voice notes at midnight. Used carefully, it is a tiny digital door
with a polite sign hanging on the handle.

Used carelessly, though, the door locks from the outside. The alarm
still exists somewhere in the settings, the reminder was definitely
created, and the meeting invitation was absolutely accepted. None
of it reaches the one person who needed to be disturbed: the owner.

That is the comic turn in the line. The speaker did not merely miss
a notification; they enrolled themselves in the silence. "Included
myself" makes the phone sound less like a tool and more like an
overzealous assistant who took the instruction literally and put
the boss on the do-not-call list.

There is also a familiar honesty to the excuse. It admits fault in
the first two words, then offers a cause that is embarrassing
rather than dramatic. No traffic jam, no mysterious emergency, no
blaming the train. Just a toggle, tapped at the wrong moment, and
a morning that quietly failed to announce itself.

Technology humor works best when the machine behaves exactly as
told and the human is the bug. Here the phone did its job
perfectly. It disturbed nobody, including the person whose whole
schedule depended on being disturbed at precisely the right time.

So the entry stays short, apologetic, and self-aware: a confession
that the quietest setting on the phone managed to mute its owner.

Revision note: tightened the wording so the apology lands before
the explanation, and let "included myself" carry the whole punchline
without adding a second excuse after it.
"""

import os
from pathlib import Path

TEXT = "My bad — I put my phone on Do Not Disturb and accidentally included myself."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
