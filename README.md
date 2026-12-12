# Hyprland mpvpaper + Auto-Freeze

Resource-efficient 4K live wallpaper setup for Hyprland using `mpvpaper` (`--vf=fps=30`, `hwdec=vaapi`, bounded demuxer cache) and `wp-autofreeze.py` to pause playback over `/tmp/mpvpaper.sock` when a fullscreen window is active.

## Requirements
- `mpvpaper`
- `python3`
- `hyprctl` (Hyprland)

## Install
1. Copy `wp-autofreeze.py` to `~/.local/bin/wp-autofreeze.py` and make it executable (`chmod +x ~/.local/bin/wp-autofreeze.py`).
2. Add the `mpvpaper` and `wp-autofreeze.py` launch lines from `autostart.lua.example` to your Hyprland autostart config.
3. Reload Hyprland (`hyprctl reload`).
