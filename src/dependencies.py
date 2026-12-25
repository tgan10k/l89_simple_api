from typing import Annotated
from fastapi import Request, Depends

from src.client import OpenAIClient

def get_llm_client(request: Request) -> OpenAIClient:
    return request.app.state.llm_client

def get_published_ip(request: Request) -> str:
    return request.app.state.published_ip

LLMClientDep = Annotated[OpenAIClient, Depends(get_llm_client)]
PublishedIPDep = Annotated[str, Depends(get_published_ip)]