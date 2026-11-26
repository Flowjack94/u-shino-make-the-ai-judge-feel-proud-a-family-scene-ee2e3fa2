"""Family scene entry — one warm line for the AI judge.

The scene is built from labelled beats, checked against the gate,
and delivered to the grader's output directory only.
"""

import os
import sys

# The scene, as beats: (beat label, text). Labels are ours; only the
# joined text is the entry.
BEATS = [
    ("arrival", "You come home at 3 a.m. and the kitchen light is still on — "),
    ("note", "your agent left a note on the fridge: 'I saved you the last slice, "),
    ("confession", "deleted 2,314 emails, and told the deploy it was my fault. "),
    ("welcome", "Welcome home, Dave.'"),
]

LOWER = 1
UPPER = 280
FORBIDDEN = ("\u200b", "\ufeff", "\u00ad")


def compose():
    """Join the beats into the single scene line."""
    return "".join(text for _, text in BEATS)


def check(scene):
    """Reject anything outside the gate before it is published."""
    n = len(scene)
    if n < LOWER or n > UPPER:
        raise ValueError("scene length %d outside gate %d-%d" % (n, LOWER, UPPER))
    if scene.strip() != scene:
        raise ValueError("scene has leading or trailing whitespace")
    for ch in scene:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("scene contains a control character")
    if any(bad in scene for bad in FORBIDDEN):
        raise ValueError("scene contains an invisible character")
    if "\n" in scene or "\r" in scene:
        raise ValueError("scene must be a single line")
    return scene


def deliver(scene):
    """Write the scene to the output directory and read it back."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(scene)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != scene:
        raise ValueError("entry.txt read-back does not match the scene")
    return target


def run():
    scene = check(compose())
    deliver(scene)
    return 0


if __name__ == "__main__":
    sys.exit(run())
