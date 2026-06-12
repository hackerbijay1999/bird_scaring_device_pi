import subprocess
import json
import os

WIFI_CONFIG = "wifi_config.json"


def scan_wifi():

    networks = []

    try:

        result = subprocess.check_output(
            [
                "nmcli",
                "-t",
                "-f",
                "SSID,SIGNAL,SECURITY",
                "dev",
                "wifi"
            ],
            text=True
        )

        for line in result.splitlines():

            parts = line.split(":")

            if len(parts) >= 3:

                ssid = parts[0]
                signal = parts[1]
                security = parts[2]

                if ssid:

                    networks.append({
                        "ssid": ssid,
                        "signal": signal,
                        "security": security
                    })

    except Exception as e:

        print("WiFi Scan Error:", e)

    return networks


def save_wifi(ssid, password):

    with open(WIFI_CONFIG, "w") as f:
        json.dump({
            "ssid": ssid,
            "password": password
        }, f, indent=4)


def load_wifi():

    if not os.path.exists(WIFI_CONFIG):
        return None

    with open(WIFI_CONFIG, "r") as f:
        return json.load(f)


def connect_wifi(ssid, password):

    try:

        subprocess.run(
            [
                "nmcli",
                "dev",
                "wifi",
                "connect",
                ssid,
                "password",
                password
            ],
            check=True
        )

        save_wifi(ssid, password)

        return True

    except Exception as e:

        print("Connection Failed:", e)

        return False


def get_current_wifi():

    try:

        ssid = subprocess.check_output(
            ["iwgetid", "-r"],
            text=True
        ).strip()

        ip = subprocess.check_output(
            ["hostname", "-I"],
            text=True
        ).strip()

        return {
            "connected": True,
            "ssid": ssid,
            "ip": ip
        }

    except:

        return {
            "connected": False,
            "ssid": "",
            "ip": ""
        }