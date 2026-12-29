import logging
import uuid
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from app.core.config import settings

log = logging.getLogger(__name__)


def read_file(path: Path) -> str:
    if path.suffix.lower() in {".md", ".txt"}:
        return path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".pdf":
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    log.warning("Skipping unsupported file: %s", path)
    return ""


def load_chunks(docs_dir: str) -> list[Document]:
    root = Path(docs_dir)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap
    )
    chunks = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        source = path.relative_to(root).as_posix()
        for i, text in enumerate(splitter.split_text(read_file(path))):
            chunks.append(
                Document(
                    id=str(uuid.uuid5(uuid.NAMESPACE_URL, f"{source}#{i}")),
                    page_content=text,
                    metadata={"source": source},
                )
            )
    return chunks
