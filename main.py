"""A game character reviews its player: ninety-nine hoarded potions,
skipped cutscenes, AFK in lava, then a rage-quit blamed on the build.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Player hoards 99 potions, skips every cutscene, "
    "leaves me AFK in lava, then rage-quits and blames my build."
)


def game_yelp() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 123 characters, in the character's voice


if __name__ == "__main__":
    game_yelp()
