import json
import socket
import subprocess
import time

SOCK_PATH = "/tmp/mpvpaper.sock"
LAST_STATE = None

def has_fullscreen_window() -> bool:
    try:
        out = subprocess.check_output(["hyprctl", "-j", "clients"], text=True)
        clients = json.loads(out)
        for c in clients:
            if c.get("fullscreen", 0) and c.get("fullscreen") != 0:
                return True
    except Exception:
        return False
    return False

def set_pause(paused: bool) -> bool:
    try:
        payload = json.dumps({"command": ["set_property", "pause", paused]}) + "\n"
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            s.connect(SOCK_PATH)
            s.sendall(payload.encode("utf-8"))
        return True
    except Exception:
        return False

while True:
    fs = has_fullscreen_window()
    if fs != LAST_STATE:
        if set_pause(fs):
            LAST_STATE = fs
    time.sleep(1.0)
