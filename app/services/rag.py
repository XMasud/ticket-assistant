from langchain_core.output_parsers import StrOutputParser

from app.core.config import settings
from app.llm.prompts import RAG_PROMPT
from app.schemas.rag import Answer, Source
from app.services.loadder import load_chunks

class RagService:

    def __init__(self, repo, llm):
        self.reo = repo
        self.chain = RAG_PROMPT | llm | StrOutputParser()

    async def ingest(self)-> int:
        """Full rebuild, so deleted or edited files leave no stale chunks."""
        chunks = load_chunks(settings.docs_dir)
        if not chunks:
            raise ValueError(f"No documents found in {settings.docs_dir}")
        await self.repo.replace_all(chunks)
        return len(chunks)

    async def ask(self, question: str) -> Answer:
        hits = await self.repo.search(question, settings.top_k)
        if not hits:
            return Answer(answer="No documents are indexed yet.", sources=[])
        context = "\n\n".join(f"[{d.metadata['source']}]\n{d.page_content}" for d, _ in hits)
        answer = await self.chain.ainvoke({"context": context, "question": question})
        sources = [
            Source(source=d.metadata["source"], distance=round(s, 4), text=d.page_content)
            for d, s in hits
        ]
        return Answer(answer=answer, sources=sources)
