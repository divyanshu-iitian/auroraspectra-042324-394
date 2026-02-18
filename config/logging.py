# config/logging.py

import logging
from config.settings import Settings

settings = Settings()

logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename=settings.LOG_FILE,  # Log to a file if set in settings
    filemode='a'  # Append mode
)

logger = logging.getLogger(__name__)

# core/entity_extraction.py

from pydantic import BaseModel, Field
from typing import Optional

class Entity(BaseModel):
    name: str
    description: Optional[str] = None
    type: str

# utils/config.py

import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    LOG_FILE: str = "app.log"
    LOG_LEVEL: int = 20  # logging.INFO by default
    DATABASE_URL: str = "sqlite:///./test.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# main.py

from fastapi import FastAPI
from api.routes import documents, entities, relationships

app = FastAPI()

app.include_router(documents.router)
app.include_router(entities.router)
app.include_router(relationships.router)

logger.info("AuroraSpectra service is running.")

# other files...

# Ensure to install dependencies from requirements.txt
# pip install -r requirements.txt