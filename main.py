#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes.

Writes a single cookable recipe line (at most 200 characters) to
entry.txt in MAKEFUN_OUTPUT_DIR, falling back to ./output/.

The line keeps the two cues that matter most for fluffy pancakes:
a 10-minute rest so the batter hydrates, and flipping only once
the surface bubbles pop.
"""

import os
from pathlib import Path

MAX_CHARS = 200

RECIPE = (
    "Mix 2 cups flour, 2 tsp baking powder, \u00bd tsp soda, salt, "
    "2 tbsp sugar into 1\u00be cups buttermilk, 2 eggs, 3 tbsp brown "
    "butter; rest 10 min, fry medium-hot, flip when bubbles pop, "
    "top with flaky salt."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        line = RECIPE.strip()
        # One-line validation: no embedded newline, within the char cap.
        assert "\n" not in line
        assert 1 <= len(line) <= MAX_CHARS, len(line)
        (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except Exception:
        # Still try to leave a valid entry behind.
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "entry.txt").write_text(RECIPE[:MAX_CHARS] + "\n", encoding="utf-8")
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
