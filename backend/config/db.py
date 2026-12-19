import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import HTTPException
from psycopg import AsyncConnection

load_dotenv(Path(__file__).parent.parent / ".env")


async def connekt():
    try:
        conn = await AsyncConnection.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            dbname=os.getenv("DB_NAME"),
            password=os.getenv("DB_PASS"),
            port=os.getenv("DB_PORT"),
        )
        print("Successfully connected to the database")
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error",
        )


async def main():
    conn = await connekt()
    await conn.close()


if __name__ == "__main__":
    asyncio.run(main())
