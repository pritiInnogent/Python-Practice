from fastapi import FastAPI
from app.utils.db import connect_db, disconnect_db
from app.routes import company_routes, category_routes, product_routes

app = FastAPI(title="Product Management API with Prisma & FastAPI")

app.include_router(company_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)

@app.on_event("startup")
async def startup():
    await connect_db()

@app.on_event("shutdown")
async def shutdown():
    await disconnect_db()

@app.get("/")
async def root():
    return {"message": "Welcome to Product Management API"}
