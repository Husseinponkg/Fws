from controllers.domain import DomainController
from fastapi import APIRouter, HTTPException, status
from models.domain import CheckDomain, CheckDomainRequest, DomainCheckResult


router = APIRouter()


@router.post('/check', response_model=DomainCheckResult, status_code=status.HTTP_200_OK)
async def checkavailable(data: CheckDomainRequest):
    check_domain = DomainController()
    raw = await check_domain.getDomainAvailability(data.domain, data.extensions)

    extensions = []
    inner = {}
    if isinstance(raw, dict):
        error_code = raw.get("error_code", 0)
        if error_code not in (0, None):
            msg = raw.get("error_msg", "Domain check failed")
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail=str(msg))
        inner = raw.get("1", {}) or raw.get("result", {}) or raw
    if not isinstance(inner, dict):
        inner = {}

    result_data = inner.get("result", {}) if isinstance(inner, dict) else {}
    if isinstance(result_data, dict):
        result_items = result_data.items()
    elif isinstance(result_data, list):
        result_items = [(r.get("extension", r.get("tld", "unknown")), r.get("code", r.get("available", 0))) for r in result_data]
    else:
        result_items = []

    for tld, code in result_items:
        extensions.append(
            CheckDomain(
                extension_name=str(tld),
                availability="taken" if code == 1 else "available",
            )
        )
    return DomainCheckResult(domain=data.domain, extensions=extensions)
