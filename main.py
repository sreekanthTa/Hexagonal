from fastapi import FastAPI
from src.adapters.web import router

app = FastAPI()
app.include_router(router, prefix="/api")
