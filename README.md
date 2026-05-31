# Swaync

A sleek [swaync](https://github.com/ErikReider/SwayNotificationCenter) configuration with a modern, minimal design, dynamic greeting, and a customizable button grid.

![Screenshot](image.png)

## Features

- **Dynamic Greeting** — A Python daemon (`greeting_daemon.py`) updates the title widget with a time-based greeting (Morning / Afternoon / Chill evening / Night mode) and reloads swaync on the fly.
- **Matugen Color Scheme** — Auto-generated colors from Material You (`colors/matugen.css`), with a `colors/gruvbox-material.css` fallback.
- **Media Player (MPRIS)** — Album art, track info, and playback controls inline.
- **Do Not Disturb** — Quick toggle to silence notifications.
- **Backlight Slider** — Adjust screen brightness with a slider (`amdgpu_bl1`).
- **Buttons Grid** — Quick-action toggles for:
  - Power profile (quiet / balanced)
  - Caffeine (idle inhibitor)
  - Microphone toggle
  - Theme switcher (light / dark)
  - System monitor (htop)
  - GTK settings (nwg-look)
  - Logout menu
- **Notification Grouping** — Collapsible app groups with batch dismiss.
- **Inline Replies** — Reply to notifications without leaving the panel.
- **Keyboard Shortcuts** — Navigate with the keyboard.
- **Launch Script** — `scripts/launch.sh` restarts both waybar and swaync together.

## Usage

Copy or symlink this repo to `~/.config/swaync`, then:

```bash
swaync &
```

For the greeting daemon (recommended):

```bash
python3 ~/.config/swaync/greeting_daemon.py &
```

### buttons-grid

The `buttons-grid` widget expects the following helper scripts in `~/.local/bin/`:

| Script | Description |
|---|---|
| `powerprofile` | Sets quiet / balanced CPU governor |
| `caffeine` | Idle inhibitor toggle |
| `mictoggle` | Microphone mute toggle |
| `themesw` | Light / dark theme switcher |

You can replace these with your own scripts, or modify `config.json` to point to different commands.

## Color Themes

The active style imports from `colors/matugen.css` by default. To switch back to the gruvbox-material theme, edit `style.css` line 1:

```diff
-@import "/home/akash/.config/swaync/colors/matugen.css";
+@import "/home/akash/.config/swaync/colors/gruvbox-material.css";
```
