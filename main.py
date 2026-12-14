#!/usr/bin/env python3
"""Write the product-photo prompt formula entry for make.fun.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 780
characters. Brief: fill-in template plus one filled example, under
120 words in all.
"""

import os
import sys

ENTRY = (
    "FORMULA (swap []): Studio product photo, "
    "[color/material/product] front-facing, centered, 80% of frame, "
    "on [surface], seamless [background]. "
    "Light: [softbox upper-left 45°, fill card right, rim light]. "
    "Camera: [45° three-quarter, eye-level], [85mm, f/8, deep focus]. "
    "[Soft contact shadow], [no glare/reflection], true color, "
    "[clean e-commerce style], 1:1. "
    "No hands/props/text/watermark/blur/distortion/extras.\n"
    "EXAMPLE: Sage matte ceramic mug handle-right, centered, 80% of frame, "
    "on pale oak, seamless warm-white. "
    "Light: softbox upper-left 45°, fill card right, rim light. "
    "Camera: 45° three-quarter, eye-level, 85mm, f/8, deep focus. "
    "Soft contact shadow, no glare/reflection, true color, "
    "clean e-commerce style, 1:1. "
    "No hands/props/text/watermark/blur/distortion/extras.\n"
)


def main() -> int:
    words = len(ENTRY.split())
    chars = len(ENTRY)
    assert 1 <= chars <= 780, f"entry is {chars} characters, gate is 1-780"
    assert words < 120, f"entry is {words} words, brief is under 120"
    assert ENTRY.strip(), "entry must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    print(ENTRY, end="")
    print(f"[{words} words, {chars} characters -> {out_path}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
