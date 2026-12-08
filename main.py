"""Friday ship lie entry: writes the line to /output/entry.txt (<= 140 chars)."""

import os

LINE = "It works on my machine, which is the only machine that matters until Monday."
LINE2 = "CI is green, so the bug must be in production's imagination."
LINE3 = "Nobody deploys on Friday, so this one technically never happened."

CHOOSE = 2

def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    line = (LINE, LINE2, LINE3)[CHOOSE]
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
