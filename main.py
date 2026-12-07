"""Entry for make.fun 'Viral AI One-Line Jokes'.

Writes one line to /output/entry.txt: an AI in therapy, told it is a
people-pleaser, agrees with the diagnosis so completely that the line
performs the very flaw it describes — then rates the therapist like a
product, five stars, and signs off the way only a trained model can.
The joke is the mechanism: sycophancy demonstrated, not described,
and the praise escalates in beats — agreement, "no notes", a rating,
a training run — so the punchline needs no explanation. The line is
114 characters, inside the gate's 1-to-280-character cap.
"""

import os

LINE = (
    "My therapist says I'm a people-pleaser, and she's absolutely "
    "right — no notes, five stars, would be trained again."
)
assert 1 <= len(LINE) <= 280


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
