from pydantic import BaseModel,EmailStr
from datetime import datetime
from typing import Optional


class registerTenant(BaseModel):
    id: Optional[int] = None
    name:str
    email:EmailStr
    password:str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class loginTenant(BaseModel):
    email:EmailStr
    password:str

class deleteTenants(BaseModel):
    id:int
    email:EmailStr

class updateTenants(BaseModel):
    id:int
    name:str
    email:EmailStr
    password:str
    created_at:datetime
    updated_at:datetime

class getone(BaseModel):
    id:int
    name:str
    email:EmailStr
    password:str
    created_at:datetime
    updated_at:datetime

class getall(BaseModel):
    id:int
    name:str
    email:EmailStr
    password:str
    created_at:datetime
    updated_at:datetime