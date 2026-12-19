from datetime import datetime, timedelta, timezone
import os
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from dotenv import load_dotenv
from fastapi import HTTPException, Request, status
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

BASE_DIR = Path(__file__).parent.parent
load_dotenv(BASE_DIR / ".env")


class AuthMiddleware:
    def __init__(
        self,
        algorithm: str = "RS256",
        private_key_path: Path = BASE_DIR / "private.pem",
        public_key_path: Path = BASE_DIR / "public.pem",
        fernet_key: str | None = None,
    ):
        self.algorithm = algorithm

        env_public_key = os.getenv("PUBLIC_KEY")
        env_private_key = os.getenv("PRIVATE_KEY")

        if env_public_key:
            self.public_key = env_public_key.replace("\\n", "\n").encode()
        elif public_key_path.exists():
            self.public_key = public_key_path.read_bytes()
        else:
            raise FileNotFoundError(
                "PUBLIC_KEY not set in .env and no public.pem found"
            )

        if env_private_key:
            self.private_key = env_private_key.replace("\\n", "\n").encode()
        elif private_key_path.exists():
            self.private_key = private_key_path.read_bytes()
        else:
            self.private_key = None

        key = fernet_key or os.getenv("FERNET_KEY")
        self.cipher = Fernet(key.encode()) if key else None

    def createToken(self, tenant_id: int | str, expires_minutes: int = 60) -> str:
        if not self.private_key:
            raise ValueError("Private key is required to sign tokens")

        tenant_value = str(tenant_id)
        if self.cipher:
            tenant_value = self.cipher.encrypt(tenant_value.encode()).decode()

        payload = {
            "tenant_id": tenant_value,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=expires_minutes),
        }
        return jwt.encode(payload, self.private_key, algorithm=self.algorithm)

    async def authorizeTenants(self, request: Request) -> str:
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Missing or invalid Authorization header",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token = auth_header.split(" ", 1)[1].strip()

        try:
            payload = jwt.decode(
                token,
                self.public_key,
                algorithms=[self.algorithm],
            )

            tenant_id = payload.get("tenant_id")
            if tenant_id is None:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Tenant ID missing from token",
                )

            if self.cipher and isinstance(tenant_id, str):
                tenant_id = self.cipher.decrypt(tenant_id.encode()).decode()

            return tenant_id

        except ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired",
                headers={"WWW-Authenticate": "Bearer"},
            )
        except (InvalidTokenError, InvalidToken):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication token",
                headers={"WWW-Authenticate": "Bearer"},
            )
