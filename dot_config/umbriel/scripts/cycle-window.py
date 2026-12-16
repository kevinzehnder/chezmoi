#!/usr/bin/env python3
"""Cycle focus in the focused scratchpad or the regular workspace."""

import json
import subprocess


def main():
    state = subprocess.run(
        ["umbriel", "focused-window", "--json"],
        capture_output=True,
        text=True,
    )
    window = json.loads(state.stdout) if state.returncode == 0 else {}
    action = (
        "scratchpad-focus-next"
        if window.get("scratchpad")
        else "window-focus-next"
    )
    return subprocess.run(
        ["umbriel", "msg", action], stdout=subprocess.DEVNULL
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
