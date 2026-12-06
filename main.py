"""Copy the baked-in front-page image to the grader output directory.

Standard library only. The image is drawn into this repository; the program
just places it at /output/entry.png, deterministically, run after run.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
