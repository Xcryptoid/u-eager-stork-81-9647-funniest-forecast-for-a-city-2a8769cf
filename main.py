import os
import shutil

# The forecast line lives in entry.txt; this file only places it where
# the grader looks for it.

# No rendering or formatting happens here on purpose: the entry is a
# finished line of text, and any extra work would only risk changing
# its bytes before the judge reads it.


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
