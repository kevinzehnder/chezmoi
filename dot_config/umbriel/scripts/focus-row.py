#!/usr/bin/env python3
"""Focus up/down in a stack, or cycle tabs in a tabbed group."""

import argparse
import json
import subprocess


def focus_action(direction, window):
    if window.get("tabbed", False):
        step = "next" if direction == "down" else "previous"
        return f"column-focus-tab-{step}"
    return f"window-focus-{direction}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direction", choices=("up", "down"))
    args = parser.parse_args()
    state = subprocess.run(
        ["umbriel", "focused-window", "--json"],
        capture_output=True,
        text=True,
        timeout=3,
    )
    try:
        window = json.loads(state.stdout) if state.returncode == 0 else {}
    except json.JSONDecodeError:
        window = {}
    if not isinstance(window, dict):
        window = {}
    return subprocess.run(
        ["umbriel", "msg", focus_action(args.direction, window)],
        stdout=subprocess.DEVNULL,
        timeout=3,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
