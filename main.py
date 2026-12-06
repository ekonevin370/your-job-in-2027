"""Entry for make.fun's "Your Job in 2027: The Sharpest Line" bounty.

Writes one line about what AI does to my job by 2027 to /output/entry.txt.
"""

import os

LINE = (
    "By 2027, my job is proofreading the apology email the AI writes after "
    "doing my job, my boss's job, and the meeting about both."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
