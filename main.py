import os
import logging
from google import auth
from pathlib import Path
from contextlib import asynccontextmanager
from pydantic_settings import BaseSettings
from fastapi import FastAPI, Body, HTTPException

from src.client import OpenAIClient, MockOpenAIClient
from src.utils import get_external_ip, get_api_key
from src.dependencies import LLMClientDep, PublishedIPDep
from src.helpers import (
    SYSTEM_INSTRUCTIONS,
    get_laws, 
    build_laws_context, 
    validate_question, 
    build_user_prompt
)

class Settings(BaseSettings):
    model_version: str = "gpt-4o-mini"
    laws_path: Path = Path("src/personal_income_tax_laws_300.json")

settings = Settings()
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app):
    app.state.published_ip = get_external_ip()

    if os.getenv("MOCK_LLM") == "true":
        app.state.llm_client = MockOpenAIClient(
            "mock_api_key"
        )
    else:
        _, project_id = auth.default()
        app.state.llm_client = OpenAIClient(
            get_api_key(project_id, "openai")
        )
    try:
        yield
    finally:
        app.state.llm_client.close()

app = FastAPI(
    title = "Demo Personal Income Tax API",
    version = "1.0.0",
    lifespan = lifespan
)

@app.get("/")
async def health_check(published_ip: PublishedIPDep):
    """ Server Health Check
    """
    return {
        "status": "healthy",
        "message": "PIT Server is running",
        "docs": f"Open Swagger at http://{published_ip}:8000/docs"
    }

@app.post("/chat")
async def chat(
    llm_client : LLMClientDep, 
    question: str = Body(..., embed = True)
):
    try:
        model_version = settings.model_version
        laws = get_laws(settings.laws_path)
        laws_context = build_laws_context(laws)

        question = validate_question(question)

        full_question = build_user_prompt(question, laws_context)

        answer = await llm_client.ask(SYSTEM_INSTRUCTIONS, full_question, model = model_version)
        return {
            "question": question,
            "answer": answer,
            "model": model_version,
            "law_count": len(laws),
        }
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except RuntimeError as error:
        raise HTTPException(status_code=500, detail=str(error))
