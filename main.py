"""One-sentence dev horror story entry for make.fun.

Writes the entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; writes directly to the destination file and
creates nothing else in the output directory.
"""

import os

ENTRY = "I pushed to production on a Friday night, the database died, and the backup I had trusted for a year turned out to be an empty folder."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
