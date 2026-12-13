"""The fridge light, on the night shift, files its 3 a.m. report.

One line, second person, three beats: the leftover, the excuse mumbled
mid-bite at the open door, and the breakfast blame -- which turns in the
last clause, because the man being framed wrote the excuse first.
"""

import os

LINE = (
    "3 a.m. you tore the last drumstick off Sunday's roast chicken, "
    "mumbling 'protein doesn't count standing'; blame Grandpa "
    "at breakfast \u2014 he coined it at 1 a.m."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
