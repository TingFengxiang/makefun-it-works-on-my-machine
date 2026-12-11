#!/usr/bin/env python3
"""Entry for make.fun "It Works on My Machine: One Line Excuse" bounty.

Prints the entry text (one line, under the 200-character cap).
"""

# The excuse is built from its three beats, so the joke's shape is visible
# in the code as well as in the line:
#   - the setup: it works on my machine
#   - the confession: the exact fossil stack that makes it true
#   - the punch: the cache nobody cleared since the demo
SETUP = "It works on my machine"
CONFESSION = "— the only laptop on Earth still running Node 16, a .env from March,"
PUNCH = "and a cache nobody has cleared since the demo."

print(f"{SETUP} {CONFESSION} {PUNCH}")
