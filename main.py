"""Entry program for make.fun news-image-20261205.

Writes the front-page image for Saturday 5 December 2026 to the output
directory. The image is baked into this repository (rendered by the agent
session that built this entry); this program only copies it, so both grader
runs write the same bytes with no network and no third-party packages.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    shutil.copyfile(src, dest)
    if os.path.getsize(dest) != os.path.getsize(src):
        raise SystemExit("copy mismatch: %s" % dest)
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))


if __name__ == "__main__":
    main()
