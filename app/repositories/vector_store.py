"""All database access lives here."""
from langchain_core.documents import Document
from langchain_postgres import PGEngine, PGVectorStore
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.config import settings


class VectorRepository:
    def __init__(self, embeddings):
        self.embeddings = embeddings

    async def start(self) -> None:
        self.db = create_async_engine(settings.database_url)
        async with self.db.begin() as conn:
            await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        self.engine = PGEngine.from_engine(self.db)
        async with self.db.connect() as conn:
            exists = await conn.scalar(
                text("SELECT to_regclass(:t)"), {"t": f"public.{settings.table_name}"}
            )
        if not exists:
            await self._init_table()
        self.store = await PGVectorStore.create(
            engine=self.engine,
            table_name=settings.table_name,
            embedding_service=self.embeddings,
        )

    async def _init_table(self, overwrite: bool = False) -> None:
        await self.engine.ainit_vectorstore_table(
            table_name=settings.table_name,
            vector_size=settings.embed_dim,
            overwrite_existing=overwrite,
        )

    async def replace_all(self, chunks: list[Document]) -> None:
        await self._init_table(overwrite=True)
        await self.store.aadd_documents(chunks, ids=[c.id for c in chunks])

    async def search(self, query: str, k: int) -> list[tuple[Document, float]]:
        return await self.store.asimilarity_search_with_score(query, k=k)

    async def ping(self) -> None:
        async with self.db.connect() as conn:
            await conn.execute(text("SELECT 1"))

    async def stop(self) -> None:
        await self.db.dispose()