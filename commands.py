import os
import requests

from dotenv import load_dotenv

load_dotenv()

APPLICATION_ID = os.getenv("DISCORD_APPLICATION_ID")
CLIENT_SECRET = os.getenv("DISCORD_CLIENT_SECRET")

if not APPLICATION_ID or not CLIENT_SECRET:
    raise RuntimeError("Missing Discord application credentials")


# Obtain OAuth2 access token
response = requests.post(
    "https://discord.com/api/v10/oauth2/token",
    data={
        "grant_type": "client_credentials",
        "scope": "applications.commands.update"
    },
    auth=(APPLICATION_ID, CLIENT_SECRET),
    timeout=15
)

response.raise_for_status()

access_token = response.json()["access_token"]


# Register /cola
command = {
    "name": "sipofcola",
    "description": "One Sip of cola",
    "type": 1,
    "integration_types": [1],
    "contexts": [0, 1, 2]
}


# Replace all global application commands
response = requests.put(
    f"https://discord.com/api/v10/applications/{APPLICATION_ID}/commands",
    headers={
        "Authorization": f"Bearer {access_token}"
    },
    json=[command],
    timeout=15
)

response.raise_for_status()

print("Command /sipofcola registered")
print(response.json())
