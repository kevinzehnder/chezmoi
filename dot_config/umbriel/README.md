# Trying Umbriel from Niri

Prepared 2026-12-14; migrated to installed Umbriel 1.0.0 after upgrade.
Actions use space-separated arguments (`spawn kitty`, not `spawn:kitty`).
The free-floating workspace layout is now named `stacking`.
Workspace number bindings use `--index` to select a workspace on the focused output.

## Start safely

1. Save your work. Logging out closes the current desktop applications.
2. Log out of Niri, select Umbriel in LightDM's session selector, and sign in.
3. Noctalia and the optional udiskie automounter start automatically.
4. To return, press Super+Shift+E, confirm logout, select Niri, and sign in.

No Niri files or login-manager settings were changed. Do not run start-umbriel
inside your existing Niri terminal for the normal session switch. If the new
session fails, Ctrl+Alt+F3 opens a TTY for troubleshooting; return to the login
screen and select Niri. Keep Niri installed.

## Familiar settings

- Scrolling layout, vertical dynamic workspaces, always-centered focused columns.
- 42% initial window width, 1/3–1/2–2/3 width presets, 16px gaps.
- Swiss German keyboard (ch, pc104), NumLock on, touchpad tap/natural scrolling.
- Current LG ultrawide on DP-2: 3840x1600 at 59.993 Hz, scale 1, origin 0,0.
  If Umbriel names the connector differently, inspect `umbriel outputs` and edit
  the output section. HDR and VRR remain disabled, as in the current Niri session.
- 14px corners and 4px borders approximate Niri's focus ring. Inactive borders
  are not identical to Niri's focus-ring-only rendering. Shadows remain off.
- Noctalia settings, scanner, video players, Xpad, and PiP open floating.

## Main shortcuts (Super is Mod)

| Shortcut | Action |
| --- | --- |
| Super+Return / Super+T | Kitty / Ghostty |
| Super+E / Super+D | Luciole / Noctalia launcher |
| Super alone | Noctalia launcher |
| Super+N | Noctalia Notes panel |
| Ctrl+Alt+L | Noctalia lock screen |
| Super+arrows or H/L | Directional focus |
| Super+J/K | Down/up in a stack; next/previous tab when tabbed |
| Super+Ctrl+arrows or H/J/K/L | Move columns/windows |
| Super+Shift+arrows or H/J/K/L | Focus another monitor |
| Super+Ctrl+Shift+arrows or H/J/K/L | Move a column to another monitor |
| Super+U/I or PageDown/PageUp | Next/previous workspace |
| Super+Ctrl+U/I or PageDown/PageUp | Move column to next/previous workspace |
| Super+1..9 / Super+Ctrl+1..9 | Switch workspace / move column |
| Super+R / Super+Shift+R | Cycle width forward/backward |
| Super+F / Super+Shift+F / Super+M | Full-width column / fullscreen / maximize to edges |
| Super+C | Center focused column |
| Super+Minus/Equal | Decrease/increase width |
| Super+Shift+Minus/Equal | Decrease/increase height within column |
| Super+V / Super+Shift+V | Toggle floating / focus floating vs tiled |
| Super+W | Toggle column tabs |
| Super+O | Overview |
| Alt+F4 | Close window |
| Super+Escape | Toggle shortcut passthrough (also escapes an inhibitor) |
| Super+Shift+E / Ctrl+Alt+Delete | Log out with confirmation |
| Super+Shift+Slash | Show configured shortcut cheatsheet |

Media, microphone, brightness, and Noctalia restart shortcuts are also ported.
Super+Shift+C uses scripts/restart-noctalia.sh to wait for the old shell to
exit and release its instance lock before starting a new shell.

## Useful Umbriel additions

- Super+P: pin/unpin the focused floating window across workspaces. Use this
  on a PiP window instead of Niri's follow-mode daemon.
- Super+J/K: next/previous tab in a tab group, otherwise focus down/up.
  scripts/focus-row.py checks the focused window's `tabbed` state.
  Super+Alt+Left/Right remain aliases for previous/next tab.
- Super+S: show/hide scratchpad.
- Super+Tab: cycle focus within the focused scratchpad, or through the regular
  workspace's windows when outside the scratchpad. The helper at
  scripts/cycle-window.py inspects focused-window --json to choose the action.
- Super+Ctrl+S: toggle the focused window into/out of the scratchpad.
  Super+Shift+S is now unbound.
- Super+Ctrl+T: cycle this workspace through scrolling, dwindle, master,
  and stacking. The default for other/new workspaces stays scrolling.
- Super+Shift+1/2/3/4: directly select scrolling/dwindle/master/stacking
  for the current workspace. Super+1..9 still switches workspaces.

## Deliberate differences

- Super+N now opens Noctalia Notes instead of renaming a workspace. The installed
  build has no matching runtime rename action. The Niri-specific script is not invoked.
- Super+Shift+P's nirius focus-and-follow action and the niriusd daemon are not
  ported. Use Super+P on a focused PiP window for native pinning.
- Super+Ctrl+C (center visible columns), Super+Ctrl+F (expand into available
  width), and Super+Ctrl+R (reset window height) are left unbound because there
  is no exact action in this build. Super+C and Super+F remain available.
- Super+Period acts on the focused row (consume/expel right), not specifically
  the bottom row. Super+Comma pulls from the column on the right.
- Screenshots use Noctalia: Print and Super+Print select a region; Ctrl+Print
  captures the focused screen; Alt+Print captures the focused window. Captures
  are saved under ~/Pictures/Screenshots and copied to the clipboard. The UI
  and filenames differ from Niri's native screenshot tool.
- Input gestures, tab presentation, and dynamic-workspace edge cases can differ
  between compositors even with similar settings.

## Portals

~/.config/xdg-desktop-portal/umbriel-portals.conf applies ONLY to Umbriel.
ScreenCast/Screenshot use the Umbriel backend. File dialogs remain GTK.
The existing generic portals.conf and Niri configuration are untouched.
No portal services were restarted in the running Niri session.

## Validation

`umbriel config validate` passed against Umbriel 1.0.0 and the migrated config
was reloaded in the running session. The active config contains 136 bindings.
Niri's configuration was not changed during the repair.
Most configuration changes reload automatically when config.toml is saved;
autostart changes require a new session.
