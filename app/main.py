from fastapi import FastAPI
from app.api.v1 import endpoint_department

app = FastAPI(title="Org structure")

app.include_router(endpoint_department.router)
