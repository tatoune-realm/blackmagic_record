
#!/usr/bin/env python3

import requests
import argparse
import sys
import urllib3
import yaml

# Charger la configuration
try:
    with open("config.yaml", "r") as file:
        config = yaml.safe_load(file)

    camera = config["camera"]
    CAMERA_IP = camera["ip"]
    CAMERA_PORT = camera.get("port", 4444)
    VERIFY_SSL = camera.get("verify_ssl", False)
    TIMEOUT = camera.get("timeout", 5)

except Exception as error:
    print(f"Erreur configuration : {error}")
    sys.exit(1)

BASE_URL = (
    f"https://{CAMERA_IP}:{CAMERA_PORT}"
    "/control/api/v1/transports/0"
)

if not VERIFY_SSL:
    urllib3.disable_warnings(
        urllib3.exceptions.InsecureRequestWarning
    )


def send_command(command):
    endpoints = {
        "start": "record",
        "stop": "stop"
    }

    url = f"{BASE_URL}/{endpoints[command]}"

    try:
        response = requests.post(
            url,
            timeout=TIMEOUT,
            verify=VERIFY_SSL
        )

        if response.status_code in (200, 202, 204):
            print(f"OK: {command.upper()} envoyé à {CAMERA_IP}")
        else:
            print(f"ERREUR HTTP {response.status_code}")
            print(response.text)
            sys.exit(1)

    except requests.RequestException as error:
        print(f"ERREUR API : {error}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Blackmagic Camera Control"
    )

    parser.add_argument(
        "action",
        choices=["start", "stop"],
        help="start ou stop recording"
    )

    args = parser.parse_args()
    send_command(args.action)


if __name__ == "__main__":
    main()
