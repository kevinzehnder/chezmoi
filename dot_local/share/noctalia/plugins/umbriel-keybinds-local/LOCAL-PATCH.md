# Local CPU-budget fix

Based on soul/umbriel-keybinds 1.7.1, community source commit
4fc5bd84de4c9c1bf097303be346a3c75d138bb6. Original author/license are retained.

The upstream TOML reader scans ordinary strings character by character in Lua.
Loading this machine's 135 bindings exceeds Noctalia 5.7's 25ms callback CPU
budget, and Noctalia disables the panel after repeated onFrameTick timeouts.

The local change in lib/toml.luau copies ordinary single-line string spans with
native string.find/string.sub operations, retaining existing escape parsing and
multiline-string handling. Baseline and patched readers produced identical
results/errors on the real config and eight additional fixtures, with include
scanning both enabled and disabled. In Lua 5.4 the parser used approximately
68,000 instructions versus the original 152,000; Luau counts may differ.
This optimisation alone did not prevent the live Luau callback timeout.

The reader now yields every eight config lines when running in a coroutine.
panel.luau resumes config.load over successive frame callbacks instead of doing
the whole load in one callback, and cancels the pending job on close/reload.
The real config was parsed over 37 resumptions with identical keybindings.
Live validation: all 135 bindings cached, zero read warnings, no new timeout
errors; closing and reopening the cached panel also succeeded.

This copy has ID local/umbriel-keybinds, and bar.luau opens that ID's panel. It
lives in Noctalia's built-in local source so git-source materialization cannot
overwrite the fix. It does NOT automatically receive upstream plugin updates.

The community version is retained but disabled. After an upstream fix, disable
this local copy, enable soul/umbriel-keybinds, and set widget.umbriel-keybinds.type
back to soul/umbriel-keybinds:bar. Do not delete local code until switched back.

No Umbriel shortcuts or Noctalia sandbox CPU limits were changed.
Original parser backup:
~/.local/state/desktop-migration/keybind-parser-20261214-114124/toml.luau
