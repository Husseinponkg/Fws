import os
from pathlib import Path
import httpx
from dotenv import load_dotenv

env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


class DomainController:
    def __init__(self, url=None, username=None, password=None):
        self.url = url or os.getenv("RSP_URL")
        self.username = username or os.getenv("RSP_AUTH_USERNAME")
        self.password = password or os.getenv("RSP_AUTH_PASSWORD")

    async def getDomainAvailability(self, name=None, tlds=None):
        params = {
            "auth_username": self.username,
            "auth_password": self.password,
            "section": "domains",
            "command": "check",
            "name": name,
            "return_type": "json",
        }
        if tlds:
            params["tlds"] = ",".join(tlds) if isinstance(tlds, (list, tuple)) else tlds

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(self.url, params=params)
            response.raise_for_status()
            try:
                return response.json()
            except Exception:
                return {}