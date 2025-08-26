
from fastapi import FastAPI
from app.models import company_extract_model
from app.api.endpoints import company_extract_api
import os


app = FastAPI(
    title="Email Company Info Extractor",
    description="Microservice Email Company Info Extractor",
    version="1.0.0",
    docs_url="/email/api/docs",
    root_path="/emailagent",
)


app.include_router(company_extract_api.router, prefix="/api",tags=["Email Extractor"])
