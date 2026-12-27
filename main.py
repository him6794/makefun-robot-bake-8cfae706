#!/usr/bin/env python3
"""Entrypoint for the robot-baking-bread image bounty.

The cartoon is rendered offline by draw.py into the checked-in
entry.png (deterministic, seeded). The grader runs this entrypoint
with MAKEFUN_OUTPUT_DIR set; it validates the checked-in image and
copies it to $MAKEFUN_OUTPUT_DIR/entry.png. Pure stdlib, no Pillow
needed at grade time.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _image_problem(path: str) -> str | None:
    """Return why the checked-in image is unusable, or None if it is fine."""
    if not os.path.isfile(path):
        return f"{path} is missing"
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"file is {size} bytes, over {MAX_BYTES}"
    if size < 1024:
        return f"file is only {size} bytes, too small to be a drawing"
    with open(path, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            return "file does not start with the PNG signature"
    return None


def main() -> None:
    """Copy the checked-in entry.png into the grader's output directory."""
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    problem = _image_problem(source)
    if problem:
        print(f"entry.png problem: {problem}", file=sys.stderr)
        raise SystemExit(1)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")


# Entry point: copy the checked-in image and stop, no other output.
if __name__ == "__main__":
    main()  # validated copy of the checked-in entry.png, nothing more
