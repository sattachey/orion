import requests
import os   
import json

from dotenv import load_dotenv, find_dotenv
from pathlib import Path

load_dotenv(Path(".env"))

url = "https://api.tailscale.com/api/v2/tailnet/tail20e067.ts.net/"
key = os.getenv("tskey")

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
