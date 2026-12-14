"""One Line to Your Boss You'd Never Send — final round entry."""

import os

MOMENT = "Regarding final_v7_REAL:"
SECOND_BEAT = 'I\'ve merged all 14 versions into one file named "please"'
CLOSING = "and left it open on your laptop, cursor blinking in the title."


def build_line():
    return " ".join([MOMENT, SECOND_BEAT, CLOSING])


LINE = build_line()


def write_entry():
    targets = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return target
        except OSError:
            continue
    return None


if __name__ == "__main__":
    print(LINE)
    write_entry()
