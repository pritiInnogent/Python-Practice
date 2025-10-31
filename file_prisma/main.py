from fastapi import FastAPI
from app.db.db import db
from app.routers import file_router

app = FastAPI(title="File Management System")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

app.include_router(file_router.router, prefix="/files", tags=["Files"])