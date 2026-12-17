# SPDX-License-Identifier: MIT
"""Deny Everything: The Cat on the Keyboard — make.fun entry.

The judged picture is a committed asset (asset.jpg, 1024x1024 JPEG,
under the 1 MiB gate): a cat caught on the keyboard, paw on the keys,
gibberish glowing on the screen behind it. This program copies the
asset byte for byte to /output/entry.png using only the Python
standard library, so every run writes exactly the same image.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "asset.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
