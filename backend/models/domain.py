from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field


class CheckDomain(BaseModel):
    extension_name: str
    availability: Literal["available", "taken"]  # or int if keeping raw 0/1


class CheckDomainRequest(BaseModel):
    domain: str
    extensions: list[str] = []


class DomainCheckResult(BaseModel):
    domain: str
    extensions: list[CheckDomain]


class RegisterDomain(BaseModel):
    tenant_id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1, max_length=100)
    tld: str = Field(..., min_length=1, max_length=24)
    status: str = "pending"
    rsp_uniq_id: Optional[int] = None
    created_at: Optional[datetime] = None
    expire_at: Optional[datetime] = None