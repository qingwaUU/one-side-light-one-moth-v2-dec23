"""Usual place, softening shadow: a reusable image-prompt recipe.

Swap only the bracketed subject. A face, a kettle, a dog, a bus, or a
street corner all have a usual place, can be seen at eye level, and
sit in plain daylight -- so nothing else in the prompt has to change
when the subject does. Eye level keeps the viewpoint honest instead
of heroic, and plain daylight refuses the flattering light that makes
generated pictures look staged.

The one forced detail is the cast shadow softening as it stretches
away from the subject, named again on the second line so it cannot
be dropped. That is plain optics: the farther a shadow travels from
what casts it, the softer its edge gets. A strawberry and a
skyscraper obey the same rule, no extra prop has to be invented, and
the softening edge quietly proves one real light source, real
distance, and a surface the subject actually rests on or stands over.

No generic quality words do empty work here. Every word points at a
place, a viewpoint, a light, or that one shadow. The entry is 135
characters over exactly two lines, inside the 140-character gate
even with the trailing newline the program writes.
"""

import os

ENTRY = (
    "[subject] in its usual place, eye level, plain daylight; "
    "its shadow softens as it stretches away\n"
    "A cast shadow softening with distance."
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
