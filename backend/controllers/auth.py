import bcrypt
from fastapi import HTTPException, Response, status
from config.db import connekt


class AuthController:
    def __init__(self, name: str | None = None, email: str | None = None, password: str | None = None, created_at=None, updated_at=None):
        self.name = name
        self.email = email
        self.password = password

    async def createtenants(self, response: Response):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Database connection not established",
            )

        try:
            async with conn.cursor() as cursor:
                check_query = "SELECT email FROM tenants WHERE email = %s"
                await cursor.execute(check_query, (self.email,))
                existing_tenant = await cursor.fetchone()

                if existing_tenant:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Tenant already exists",
                    )

                hashed_password = bcrypt.hashpw(
                    self.password.encode("utf-8"), bcrypt.gensalt()
                ).decode("utf-8")

                query = """
                    INSERT INTO tenants (name, email, password, created_at, updated_at)
                    VALUES (%s, %s, %s, NOW(), NOW())
                    RETURNING id, name, email, created_at, updated_at
                """
                values = (self.name, self.email, hashed_password)

                await cursor.execute(query, values)
                new_tenant = await cursor.fetchone()
                await conn.commit()

                return new_tenant

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create tenant: {str(e)}",
            )
        finally:
            await conn.close()

    async def LoginTenant(self, response: Response):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="connection not established",
            )
        try:
            async with conn.cursor() as cursor:
                query = "SELECT id, name, email, password, created_at, updated_at FROM tenants WHERE email = %s"
                await cursor.execute(query, (self.email,))
                tenant = await cursor.fetchone()

                if not tenant:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="tenant not found",
                    )

                stored_password = tenant[3]
                is_valid = bcrypt.checkpw(
                    self.password.encode("utf-8"), stored_password.encode("utf-8")
                )
                if not is_valid:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="invalid password",
                    )

                return {
                    "id": tenant[0],
                    "name": tenant[1],
                    "email": tenant[2],
                    "created_at": tenant[4],
                    "updated_at": tenant[5],
                }

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"internal server error: {str(e)}",
            )
        finally:
            await conn.close()

    async def deleteTenants(self):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="connection not established",
            )
        try:
            async with conn.cursor() as cursor:
                check_query = "SELECT email FROM tenants WHERE email = %s"
                await cursor.execute(check_query, (self.email,))
                existing_tenants = await cursor.fetchone()

                if not existing_tenants:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="tenant not found",
                    )

                query = "DELETE FROM tenants WHERE email = %s"
                await cursor.execute(query, (self.email,))
                await conn.commit()

                return {"message": "tenant deleted"}

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"internal server error: {str(e)}",
            )
        finally:
            await conn.close()

    async def getonetenants(self):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="connection not established",
            )
        try:
            async with conn.cursor() as cursor:
                query = "SELECT id, name, email, created_at, updated_at FROM tenants WHERE email = %s"
                await cursor.execute(query, (self.email,))
                tenant = await cursor.fetchone()

                if not tenant:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="tenant not found",
                    )

                return {
                    "id": tenant[0],
                    "name": tenant[1],
                    "email": tenant[2],
                    "created_at": tenant[3],
                    "updated_at": tenant[4],
                }

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"internal server error: {str(e)}",
            )
        finally:
            await conn.close()

    async def getalltenants(self):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="connection not established",
            )
        try:
            async with conn.cursor() as cursor:
                query = "SELECT id, name, email, created_at, updated_at FROM tenants"
                await cursor.execute(query)
                tenants = await cursor.fetchall()

                if not tenants:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="tenants not found",
                    )

                return [
                    {
                        "id": row[0],
                        "name": row[1],
                        "email": row[2],
                        "created_at": row[3],
                        "updated_at": row[4],
                    }
                    for row in tenants
                ]

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"internal server error: {str(e)}",
            )
        finally:
            await conn.close()

    async def updatetenants(self):
        conn = await connekt()
        if not conn:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="connection not established",
            )
        try:
            async with conn.cursor() as cursor:
                check_query = "SELECT id FROM tenants WHERE email = %s"
                await cursor.execute(check_query, (self.email,))
                existing_tenant = await cursor.fetchone()

                if not existing_tenant:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="tenant not found",
                    )

                if self.password:
                    hashed_password = bcrypt.hashpw(
                        self.password.encode("utf-8"), bcrypt.gensalt()
                    ).decode("utf-8")
                    query = """
                        UPDATE tenants
                        SET name = %s, email = %s, password = %s, updated_at = NOW()
                        WHERE email = %s
                        RETURNING id, name, email, created_at, updated_at
                    """
                    values = (self.name, self.email, hashed_password, self.email)
                else:
                    query = """
                        UPDATE tenants
                        SET name = %s, email = %s, updated_at = NOW()
                        WHERE email = %s
                        RETURNING id, name, email, created_at, updated_at
                    """
                    values = (self.name, self.email, self.email)

                await cursor.execute(query, values)
                updated_tenant = await cursor.fetchone()
                await conn.commit()

                return {
                    "id": updated_tenant[0],
                    "name": updated_tenant[1],
                    "email": updated_tenant[2],
                    "created_at": updated_tenant[3],
                    "updated_at": updated_tenant[4],
                }

        except HTTPException:
            raise
        except Exception as e:
            await conn.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"internal server error: {str(e)}",
            )
        finally:
            await conn.close()