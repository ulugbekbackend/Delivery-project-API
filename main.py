from fastapi import FastAPI
from auth_routes import auth_router
from order_routes import order_router
from product_routes import product_router
from fastapi_jwt_auth import AuthJWT
from config import settings
from pydantic import BaseModel


app=FastAPI(
    title="Delivery project API",
    summary="""Delivery project: To create a fast, efficient, and scalable API using the FastAPI framework.""",
    description="A food delivery project using FastAPI is a high-performance, modern web application API that handles the logic for a food ordering system, leveraging Python's type hints and Pydantic for robust data validation and automatic documentation. "
)


class Settings(BaseModel):
    authjwt_secret_key: str = settings.secret_key


@AuthJWT.load_config
def get_config():
    return Settings()


app.include_router(auth_router)
app.include_router(order_router)
app.include_router(product_router)

@app.get('/')
async def root():
    return {'message':'Bu asosiy sahifa '}