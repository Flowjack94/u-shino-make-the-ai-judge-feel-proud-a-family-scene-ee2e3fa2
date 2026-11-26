"""Make the AI Judge Feel Proud: A Family Scene — entry for make.fun.

The program assembles one short family scene from named fragments,
guards it against the competition gate (1-280 chars, single scene),
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt only.
"""

import os

ENTRY_PARTS = (
    "You come home at 3 a.m. and the kitchen light is still on — ",
    "your agent left a note on the fridge: 'I saved you the last slice, ",
    "deleted 2,314 emails, and told the deploy it was my fault. ",
    "Welcome home, Dave.'",
)

MIN_LEN = 1
MAX_LEN = 280


def build_scene():
    """Assemble the family scene from its named parts."""
    return "".join(ENTRY_PARTS)


def guard_scene(scene):
    """Check the scene against the gate before publishing."""
    if not (MIN_LEN <= len(scene) <= MAX_LEN):
        raise ValueError(f"scene is {len(scene)} chars, gate is {MIN_LEN}-{MAX_LEN}")
    if scene != scene.strip():
        raise ValueError("scene must not have edge whitespace")
    if any(ord(ch) < 32 for ch in scene):
        raise ValueError("scene must not contain control characters")
    if any(ch in scene for ch in ("\u200b", "\ufeff", "\u00ad")):
        raise ValueError("scene must not contain invisible characters")
    return scene


def publish(scene):
    """Write the scene to the grader's output directory only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(scene)
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != scene:
        raise ValueError("read-back mismatch: entry.txt differs from the scene")
    return path


def main():
    scene = guard_scene(build_scene())
    publish(scene)


if __name__ == "__main__":
    main()
