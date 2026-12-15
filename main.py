"""One Formula, Same Face entry: writes the formula to /output/entry.txt."""

import os

ENTRY = """SAME FACE EVERY SCENE - Mara, 34
FACE LOCK (never reword): oval face, wide-set green eyes one eye-width apart, straight dark brows, thin scar through left brow, straight nose, full lower lip, copper hair, center part, freckles across nose.
STYLE+LIGHT LOCK (paste verbatim): 35mm film still, muted teal-and-amber palette, fine grain, window key from camera-left at 45 degrees, warm rim light, 3200K practicals, lifted blacks, low contrast.
TEMPLATE: [FACE LOCK] + [STYLE+LIGHT LOCK] + {scene} + {pose: standing, chin level} + {wardrobe: rust sweater} + {camera: 50mm, eye-level, waist-up}
THREE SCENES (only scene changes): 1) rainy bookshop doorway, wet pavement. 2) night-market stall, steam, lanterns behind her. 3) dawn ferry deck, grey sea.
CHECK, pass or regenerate: scar on left brow, not right; eye spacing unchanged; key still from camera-left; teal-amber palette, no neon creep; freckles present; five fingers; grain visible, skin not plastic. Never edit the locks to fix drift.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
