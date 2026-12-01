#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one-liner entry (stdlib only).

Writes the final line to /output/entry.txt and exits 0.
"""
import os

LINE = "I cleaned the shared drive at 4:47 PM so Monday would start fresh. The Q4 board deck was the biggest file, so I deleted it first. It is now zero bytes. Monday is going to be very fresh."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
