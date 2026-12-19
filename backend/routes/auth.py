from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from controllers.auth import AuthController
from middleware.auth import AuthMiddleware
from models.auth import deleteTenants, getall, getone, loginTenant, registerTenant, updateTenants

router = APIRouter()
auth_middleware = AuthMiddleware()


async def tenant_auth(request: Request) -> str:
    return await auth_middleware.authorizeTenants(request)


# PUBLIC: No Depends needed
@router.post("/reg", status_code=status.HTTP_201_CREATED)
async def register(data: registerTenant, response: Response):
    auth_controller = AuthController(
        name=data.name,
        email=data.email,
        password=data.password,
        created_at=data.created_at,
        updated_at=data.updated_at,
    )
    return await auth_controller.createtenants(response)


# PUBLIC: No Depends needed (user is logging in to get a token)
@router.post("/login", status_code=status.HTTP_200_OK)
async def login(data: loginTenant, response: Response):
    auth_controller = AuthController(
        email=data.email,
        password=data.password,
    )
    return await auth_controller.LoginTenant(response)


# PROTECTED: Uses tenant_auth and receives the decrypted tenant_id
@router.get("/one/{id}", status_code=status.HTTP_200_OK)
async def get_one_tenant(
    id: int,
    response: Response,
    current_tenant_id: str = Depends(tenant_auth),
):
    # Optional isolation check: ensure tenant only fetches their own record
    if str(id) != str(current_tenant_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this tenant",
        )

    auth_controller = AuthController(id=id)
    return await auth_controller.getonetenants(response)


# PROTECTED: Delete route
@router.delete("/delete/{id}", status_code=status.HTTP_200_OK)
async def delete_tenant(
    id: int,
    response: Response,
    current_tenant_id: str = Depends(tenant_auth),
):
    if str(id) != str(current_tenant_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this tenant",
        )

    auth_controller = AuthController(id=id)
    return await auth_controller.deletetenants(response)
@router.get("/all", status_code=status.HTTP_200_OK, dependencies=[Depends(tenant_auth)])
async def get_all_tenants(response: Response):
    auth_controller = AuthController()
    return await auth_controller.getalltenants(response)

@router.put("/update/{id}", status_code=status.HTTP_200_OK)
async def update_tenant(
    id: int,
    data: updateTenants,
    response: Response,
    current_tenant_id: str = Depends(tenant_auth),
):
    # Prevent Tenant A from updating Tenant B's profile
    if str(id) != str(current_tenant_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this tenant",
        )

    auth_controller = AuthController(
        id=id,
        name=data.name,
        email=data.email,
        password=data.password,
        updated_at=data.updated_at,
    )
    return await auth_controller.updatetenants(response)

