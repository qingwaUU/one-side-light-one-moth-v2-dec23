"""The dust-free patch: a reusable image-prompt recipe.

Swap only the bracketed subject. A kettle, a dog, a chair, a bus, or
a portrait sitter can all be alone at eye level against a plain
backdrop, lit by one window, with no text to garble. Those four
constraints remove the usual failure modes of generated pictures:
cluttered scenes, heroic angles, mixed light sources, and invented
lettering. Nothing else in the prompt has to change when the subject
does, which is what makes it reusable.

The one forced detail is the dust-free patch where the subject
rests, named again on the second line so it cannot be dropped. It
is the clean silhouette left where a thing has long sat while dust
settled around it. That single patch quietly proves contact with a
real surface, real time passing, and a subject that belongs in its
place rather than floating in front of a backdrop. It needs no
extra prop and no quality-word filler: every word points at the
subject, the viewpoint, the backdrop, the one light, or that patch.
A prompt that survives swapping its subject is the whole point.

The entry is 137 characters over exactly two lines, inside the
140-character gate even with the trailing newline written below.
"""

import os

ENTRY = (
    "[subject] alone, eye level, plain backdrop, one window light, "
    "no text; a dust-free patch where it rests\n"
    "A dust-free patch where it rests."
)

assert 1 <= len(ENTRY) <= 138, len(ENTRY)
assert len(ENTRY.splitlines()) == 2
for word in ("stunning", "beautiful", "realistic", "8k", "masterpiece"):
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
