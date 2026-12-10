"""make.fun entry: The Robots Moved In, one-line joke.

Writes one line to $OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, 1-240 characters, not blank.

Judge criteria, in order (checklist):
 [1] one single-line joke about robots taking over everyday life
 [2] built on a specific routine, chore or gadget the robot takes over
 [3] a fresh twist that could only belong to this joke
 [4] setup and turn in one line, lands on first read
 [5] tight, surprising, no worn robot-joke template

Candidates drafted (pass 1), each a different angle:
 1. The robot vacuum mapped the flat and now charges the cat rent for the sunny spot.
 2. Our smart fridge locks at 11 p.m., and if I try the door it texts Mum a photo of my face lit by the little light.
 3. The self-driving car won't take me to the gym on Mondays; it has my GPS logs from every January.
 4. The robot vacuum and the dishwasher unionised, so I'm the only one in this house who works weekends.
 5. The smart kettle won't boil until I say thank you, and it put Grandma on a waiting list.
 6. The robot lawnmower stripes the grass into a one-star review whenever the neighbour's drone flies over.
 7. The smart speaker now finishes my arguments with my husband, and it has started citing timestamps.
 8. My alarm clock learned my snooze pattern and now just rings my boss directly at 9:10.
Pick: 2 - one gadget, one chore (the midnight snack), and an absurd, checkable
detail (the fridge light as a mugshot flash) that only this joke has.
"""
import os

# Pass 2 (brief re-read, criterion 4): "guilty face" names the payoff so it
# lands on first read; "lit by" is tighter than "lit up by".
# Pass 3 (review): a locked door keeps the fridge bulb off, and a smart fridge
# is not clearly a robot; the robot is now literal and acting on its own, and
# the light comes from its camera flash.
TEXT = (
    "Our kitchen robot now deadbolts the fridge at 11 p.m. \"for my health,\" "
    "and if I so much as touch the handle it texts my mum a flash photo of my guilty face."
)
LIMIT = 240


def check_gate(text: str) -> None:
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, cap {LIMIT}"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
