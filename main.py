#!/usr/bin/env python3
"""One-line excuse, assembled from its three beats."""

CLAIM = "It works on my machine"
FOSSIL_STACK = "— the only laptop on Earth still running Node 16, a .env from March,"
UNCLEARED_CACHE = "and a cache nobody has cleared since the demo."

def excuse_line():
    return " ".join([CLAIM, FOSSIL_STACK, UNCLEARED_CACHE])


if __name__ == "__main__":
    print(excuse_line())
