"""One side light, one moth: a reusable image-prompt recipe.

The recipe is deliberately small. Keep the subject sharp, light it from
one side only, and put it against a worn plain background while it is
mid-use -- being held, worn, opened, ridden, or otherwise caught in the
middle of its ordinary job rather than posed for display. One side
light gives every subject the same honest modelling: a bright edge, a
falling shadow, and texture you can actually see. A worn background
stops the scene looking like a showroom, and mid-use gives the subject
a reason to be there.

The forced detail is the white moth blurring across one corner, named
again on the second line so it cannot be dropped. It is small enough
never to fight the subject, bright enough to register against almost
anything, and its blur proves the moment was caught rather than staged.

That is why it travels: swap in a portrait, a product, an animal, or a
street subject and nothing else has to change. The light, the worn
setting, the use, and the moth still agree with each other. There are
no generic quality words doing empty work -- every word points at
something a camera could show.
"""

import os

ENTRY = (
    "[subject] sharp in one side light, worn plain background, mid-use; "
    "a white moth blurs across one corner.\n"
    "A white moth, wings blurred."
)

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert len(ENTRY.splitlines()) == 2
for word in ("stunning", "beautiful", "realistic", "8k"):
    assert word not in ENTRY.lower(), word


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
