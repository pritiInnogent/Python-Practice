
from fastapi import FastAPI, Request
from app.database import engine, Base
from app.routes import company_routes, category_routes, product_routes
from app.core.logging_config import logger

app = FastAPI(title='Product Management API')

# create tables
Base.metadata.create_all(bind=engine)

app.include_router(company_routes.router)
app.include_router(category_routes.router)
app.include_router(product_routes.router)

@app.middleware('http')
async def log_requests(request: Request, call_next):
    logger.info('Incoming: %s %s', request.method, request.url)
    response = await call_next(request)
    logger.info('Completed: %s %s', request.method, response.status_code)
    return response

@app.get('/')
def root():
    return {'message': 'Product Management API up'}
