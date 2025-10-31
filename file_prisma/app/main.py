from fastapi import FastAPI
from app.routes.data_routes import router
from app.utils.db import connect_db, disconnect_db

app = FastAPI(title="File Operations with Prisma ORM")

app.include_router(router)

@app.on_event("startup")
async def on_start():
    await connect_db()

@app.on_event("shutdown")
async def on_shutdown():
    await disconnect_db()
