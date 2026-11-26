#!/usr/bin/env python3
"""Write the entrant's own make.fun username to /output/entry.txt."""

import os

USERNAME = "ibrahim1708x"

# The bounty gates the username at 1-30 characters, one word, nothing else.
if not 1 <= len(USERNAME) <= 30 or any(c.isspace() for c in USERNAME):
    raise SystemExit("username must be a single word of 1-30 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(USERNAME)
