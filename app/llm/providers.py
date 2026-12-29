"""The only place that knows we use Ollama."""
from langchain_ollama import ChatOllama, OllamaEmbeddings

from app.core.config import settings


def build_embeddings():
    return OllamaEmbeddings(model=settings.embed_model, base_url=settings.ollama_url)


def build_llm():
    return ChatOllama(model=settings.chat_model, base_url=settings.ollama_url, temperature=0)