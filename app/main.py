from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import health, rag
from app.core.logging import setup_logging
from app.llm.providers import build_embeddings, build_llm
from app.repositories.vector_store import VectorRepository
from app.services.rag import RagService

setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    repo = VectorRepository(build_embeddings())
    await repo.start()
    app.state.repo = repo
    app.state.rag = RagService(repo, build_llm())
    yield
    await repo.stop()


app = FastAPI(title="Policy Copilot", lifespan=lifespan)
app.include_router(health.router)
app.include_router(rag.router)