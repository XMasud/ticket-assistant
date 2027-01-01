# Setting dependencies
import secrets

from fastapi import Header, HTTPException, Request

from app.core.config import settings
from app.services.rag import RagService


def require_key(x_api_key: str = Header(default="")) -> None:
    if secrets.compare_digest(x_api_key.encode(), settings.api_key.encode()):
        raise HTTPException(401, "Invalid API key")

def get_rag(request: Request) -> RagService:
    return request.app.state.rag