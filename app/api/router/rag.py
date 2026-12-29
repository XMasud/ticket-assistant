import logging

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_rag, require_key
from app.schemas.rag import Answer, Question
from app.services.rag import RagService

log = logging.getLogger(__name__)

router = APIRouter(dependencies=[Depends(require_key)])


@router.post("/ingest")
async def ingest(rag: RagService = Depends(get_rag)):
    try:
        return {"chunks": await rag.ingest()}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        log.exception("Ingest failed")
        raise HTTPException(503, "Ingest failed, check the server logs")


@router.post("/ask", response_model=Answer)
async def ask(body: Question, rag: RagService = Depends(get_rag)):
    try:
        return await rag.ask(body.question)
    except Exception:
        log.exception("Ask failed")
        raise HTTPException(503, "Model or database unavailable, check the server logs")