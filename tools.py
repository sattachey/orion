import os
from pathlib import Path

import requests
from dotenv import  load_dotenv

load_dotenv(Path(".env"))

tailnet = os.getenv("TAILSCALE_TAILNET")
url = f"https://api.tailscale.com/api/v2/tailnet/{tailnet}/"
key = os.getenv("TAILSCALE_API_KEY")

headers = {
  "Authorization": "Bearer " + str(key)
}

def load_tools():
    skills = Path("SKILLS.md").read_text(encoding="utf-8")
    return skills

def list_devices():
    response = requests.get(
        url + "devices",
        headers=headers
    )

    output = response.json()

    devices = [
        {
            "name": device['hostname'],
            "user": device['user'],
            "os": device['os'],
            "address":device['addresses'][0],
            "connected_to_control": device['connectedToControl']
        }
        for device in output['devices']
    ]

    data = [{
        "total_devices": len(devices),
        "devices": devices
    }]

    return data
