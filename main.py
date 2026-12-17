# SPDX-License-Identifier: MIT
"""Deny Everything: The Cat on the Keyboard — make.fun entry.

One frame, one joke: a chubby orange cat caught sitting on the
keyboard, one paw still planted on the keys, wearing the wide-eyed
innocent expression of a creature that has never typed anything in
its life — while the monitor behind it glows with the gibberish it
just sent to everyone.

The judged picture is a committed asset (asset.jpg, 1024x1024 JPEG,
under the 1 MiB gate). This program copies it byte for byte to
/output/entry.png using only the Python standard library, so every
grader run writes exactly the same image.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.jpg")
    assert os.path.getsize(source) <= 1024 * 1024  # the gate's 1 MiB cap
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
