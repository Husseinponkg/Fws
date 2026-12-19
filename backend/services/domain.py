import os
import requests
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent.parent / '.env'
load_dotenv(env_path)

class DomainService:
    def __init__(self, url=None, auth_username=None, auth_password=None):
        self.url = url or os.getenv('RSP_URL')
        self.username = auth_username or os.getenv('RSP_AUTH_USERNAME')
        self.password = auth_password or os.getenv('RSP_AUTH_PASSWORD')

    def getResselerPanelAuth(self, section="domains", command="check", **params):
        payload = {
            "auth_username": self.username,
            "auth_password": self.password,
            "section": section,
            "command": command,
            **params
        }

        response = requests.post(self.url, data=payload)
        return response.json()