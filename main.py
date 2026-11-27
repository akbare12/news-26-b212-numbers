#!/usr/bin/env python3
"""Entry point for news-image-20261126 (b212 numbers variant).

The front page is rendered at build time by gen.py into entry.png.
This file only copies that PNG into the grader's output directory.

It is deliberately standard-library-only: the grader runs with no
third-party packages installed, so importing PIL or numpy here would
fail the run. The copy uses shutil.copyfile directly, which keeps the
output readable (mode 0644) for every user, including the scorer.
Never use tempfile.mkstemp plus os.replace here: mkstemp creates the
file mode 0600, which the scorer (a different user) cannot read.
"""
import os
import shutil


def _output_path():
    """Resolve the grader output path for entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _source_path():
    """Locate entry.png next to this file in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    src = _source_path()
    dst = _output_path()
    if not os.path.isfile(src):
        raise SystemExit("entry.png not found next to main.py: %s" % src)
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    # Only the output file gets a mode change; never chmod a directory.
    os.chmod(dst, 0o644)
    return dst


if __name__ == "__main__":
    print(main())
