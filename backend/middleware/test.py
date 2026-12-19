from cryptography.fernet import Fernet,InvalidToken
import os 
from pathlib import Path
from datetime import datetime,timedelta,timezone
from jwt.exceptions import InvalidTokenError,ExpiredSignatureError
import jwt
from dotenv import load_dotenv
from fastapi import HTTPException,status,Request


BASE_DIR=Path(__file__).parent.parent
load_dotenv=BASE_DIR / ".env"

class Authmiddleware:
    def __init__(self,algorithm:str="RS256",
                 public_key_path:Path=BASE_DIR / 'public_key.pem',
                 private_key_path:Path=BASE_DIR /"private_key.pem",
                 fernet_key:str | None =None
                 ):
        self.algorithm=algorithm
        if not public_key_path.exists():
            raise FileNotFoundError(f"file not found")
        self.public_key=public_key_path.read_bytes()
        self.private_key=(private_key_path.read_bytes() if private_key_path else None)
        key=fernet_key or os.getenv("FERNET_KEY")
        self.cipher=Fernet(key.encode()) if key else  None

    def createToken(self,tenant_id:int | str,expires_minutes:int=60)-> str:
        if not self.private_key:
            raise FileNotFoundError(f"file not found")
        tenant_value=str(tenant_id)
        if self.cipher:
            tenant_value=self.cipher.encrypt(tenant_value.encode()).decode()

        payload={
            "tenant_id":tenant_value,
            "exp":datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
        }
        return jwt.encode(payload,self.private_key,algorithm=self.algorithm)


    async def authorizeTenants(self,request :Request)-> str:
        auth_header=request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="missing otr invalid authorizatiom header",
                headers={"WWW-authnicticate":"Bearer"}
            )
        token =auth_header.split(" ",1)[1].strip()

        try:
            payload=jwt.decode(
                token,
                self.public_key,
                algorithms=[self.algorithm]
            )
            tenant_id=payload.get("tenant_id")
            if tenant_id is None:
                raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="missinfg tenat"
                )
            if self.cipher and isinstance(tenant_id,str):
                tenant_id=self.cipher.decrypt(tenant_id.encode()).decode()
            return tenant_id
        except ExpiredSignatureError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="token has expired",
                headers={"WWW-Authenticate":"Bearer"},
            )
        except (InvalidTokenError,InvalidToken):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="invalid auth token",
                headers={"WWW-Authenticate":"Bearer"},
            )
        
        