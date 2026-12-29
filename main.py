#!/usr/bin/env python3
"""
Whitespace Squeezer Solution for competition:
u-hazel-marten-61-8892-whitespace-squeezer-fastest-3c064f36

This script reads the input file from /input/<id>.in, normalizes whitespace
according to the rules, and writes the output to /output/<id>.out.

Rules implemented:
1. Every run of consecutive spaces or tabs collapses to a single space.
2. Each line is trimmed: no leading or trailing whitespace remains on any line.
3. Empty lines stay empty; line structure and newlines are preserved.
4. Correctly handles 0-byte files (outputs 0 bytes) and files with/without trailing newlines.
5. High performance (O(N) time complexity) using optimized regex and string operations.
"""

import os
import pathlib
import sys
import re


def normalize_whitespace() -> None:
    input_dir = pathlib.Path("/input")
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Locate the input file in /input
    input_files = list(input_dir.glob("*.in"))
    if not input_files:
        sys.stderr.write("Error: No input file found in /input\n")
        sys.exit(1)

    in_file = input_files[0]
    file_id = in_file.stem
    out_file = output_dir / f"{file_id}.out"

    # Read raw bytes to handle empty files (0 bytes) correctly
    raw_data = in_file.read_bytes()
    if not raw_data:
        out_file.write_bytes(b"")
        sys.exit(0)

    # Decode UTF-8 text
    text = raw_data.decode("utf-8", errors="replace")

    # Pre-compile regular expression for fast space/tab collapsing
    space_pattern = re.compile(r"[ \t]+")

    # Determine trailing newline status to preserve exact line structure
    has_trailing_newline = text.endswith("\n")

    # Split lines
    lines = text.split("\n")
    if has_trailing_newline and lines and lines[-1] == "":
        lines.pop()

    # Process each line efficiently
    processed_lines = []
    for line in lines:
        if not line:
            processed_lines.append("")
        else:
            # Collapse consecutive spaces/tabs and trim leading/trailing whitespace
            cleaned = space_pattern.sub(" ", line).strip(" \t")
            processed_lines.append(cleaned)

    # Reconstruct text with original newline convention
    output_text = "\n".join(processed_lines)
    if has_trailing_newline:
        output_text += "\n"

    # Write output UTF-8 bytes
    out_file.write_text(output_text, encoding="utf-8")
    sys.exit(0)


if __name__ == "__main__":
    normalize_whitespace()
