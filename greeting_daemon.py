#!/usr/bin/env python3
import json
import os
import subprocess
import sys
import time
from datetime import datetime

CONFIG_PATH = os.path.expanduser("~/.config/swaync/config.json")

def get_greeting():
    hour = datetime.now().hour

    if 5 <= hour < 12:
        return "Morning vibe"
    elif 12 <= hour < 17:
        return "Afternoon mode"
    elif 17 <= hour < 22:
        return "Chill evening"
    else:
        return "Night mode"
        
def update_config_greeting():
    try:
        if not os.path.exists(CONFIG_PATH):
            return

        with open(CONFIG_PATH, "r") as f:
            config = json.load(f)

        current_greeting = get_greeting()
        
        # Check if the title text needs updating
        title_config = config.get("widget-config", {}).get("title", {})
        if title_config.get("text") == current_greeting:
            return # No change needed

        # Update greeting
        if "widget-config" not in config:
            config["widget-config"] = {}
        if "title" not in config["widget-config"]:
            config["widget-config"]["title"] = {}
            
        config["widget-config"]["title"]["text"] = current_greeting

        with open(CONFIG_PATH, "w") as f:
            json.dump(config, f, indent=4)

        # Reload SwayNC configuration
        subprocess.run(["swaync-client", "-R"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Error updating greeting: {e}", file=sys.stderr)

def main():
    # Run once on startup
    update_config_greeting()

    # Subscribe to swaync events to update when control center becomes visible
    try:
        proc = subprocess.Popen(
            ["swaync-client", "-s"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True
        )
        
        for line in proc.stdout:
            try:
                data = json.loads(line.strip())
                # Update when panel becomes visible
                if data.get("visible") is True:
                    update_config_greeting()
            except Exception:
                continue
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        print(f"Daemon error: {e}", file=sys.stderr)
        # Fallback loop in case swaync-client -s fails/exits
        while True:
            update_config_greeting()
            time.sleep(60)

if __name__ == "__main__":
    main()
