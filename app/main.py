from fastapi import FastAPI
from app.routers.upload import router

app=FastAPI()

app.include_router(router)