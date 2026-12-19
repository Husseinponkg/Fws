from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
#routes
from routes.auth import router as auth_router
from routes.domain import router as domain_router



origins=[
    "http://localhost:5173",
    
]

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_headers=["*"],
    allow_credentials=True,
    allow_methods=["*"]
)
app.include_router(auth_router,prefix='/auth')
app.include_router(domain_router,prefix='/domain')

if __name__=="__main__":
    uvicorn.run("main:app",host="127.0.0.1",port="8000",log_config="info")


