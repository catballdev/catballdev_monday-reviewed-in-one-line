#!/usr/bin/env python3
"""Read line.txt and write its exact contents to entry.txt in the output directory."""

import os
from pathlib import Path

# Read the one-line entry from line.txt relative to this script's location
line_path = Path(__file__).resolve().parent / "line.txt"
with open(line_path, "r", encoding="utf-8") as f:
    content = f.read()

# Determine output directory: honour MAKEFUN_OUTPUT_DIR or default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Create the output directory if it doesn't already exist
os.makedirs(output_dir, exist_ok=True)

# Write entry.txt with world-readable file mode (0644)
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(content)
os.chmod(output_path, 0o644)