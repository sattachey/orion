import requests
import os                                                                                                                                                                                                          
from dotenv import load_dotenv, find_dotenv
from pathlib import Path
load_dotenv(Path(".env"))

url = "https://api.tailscale.com/api/v2/tailnet/tail20e067.ts.net/"
key = os.getenv("tskey")

headers = {
  "Authorization": "Bearer " + str(key)
}


def list_devices():
    response = requests.get(
        url + "devices",
        headers=headers
    )
    return response.json()
