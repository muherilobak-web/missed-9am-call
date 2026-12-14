#!/usr/bin/env python3
# One missed call, one honest line, delivered exactly as written.

import os
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 — I spent 20 minutes in the wrong "
    "Zoom waiting room, politely waving at nobody."
)


def candidate_folders():
    folders = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folders.append(Path(configured) / "output")
    folders.append(Path("/output"))

    unique = []
    for folder in folders:
        if folder not in unique:
            unique.append(folder)
    return unique


def deliver(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(EXCUSE, encoding="utf-8")
    os.chmod(destination, 0o644)


def main():
    delivered = 0
    failures = []
    for folder in candidate_folders():
        try:
            deliver(folder)
            delivered += 1
        except OSError as error:
            failures.append(f"{folder}: {error}")
    if delivered == 0:
        raise SystemExit("Could not write entry.txt: " + "; ".join(failures))


if __name__ == "__main__":
    main()
