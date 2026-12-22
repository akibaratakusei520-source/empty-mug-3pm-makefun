"""Empty Mug, 3 PM: one text message from a desk mug begging for a refill.

The mug has been empty since the 10 a.m. coffee, has watched its owner
drink water, a smoothie, and make eye contact with the kettle, and at
3 p.m. it finally texts — polite for exactly one word ("hi"), then
straight to blackmail, because a mug has nothing left to lose. The whole
entry is the single message below; this program just delivers it to
/output/entry.txt exactly as written, under the 160-character cap.
"""
import os

TEXT = (
    "hi. it's me, your mug. empty since 10. water, a smoothie, eye "
    "contact with the kettle — noted. it's 3pm. refill me or i tell "
    "the espresso machine you cried."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(len(TEXT), "characters:", TEXT)


if __name__ == "__main__":
    main()
