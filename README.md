# Policy Copilot (FastAPI + LangChain + pgvector + Ollama)

1. Install Ollama, then: `ollama pull gemma4:e4b` and `ollama pull embeddinggemma`
2. `cp .env.example .env` and change the key
3. Put your .md, .txt or .pdf files in `data/techcorps-docs/<folder>/`
4. `docker compose up --build`
5. Index: `curl -X POST localhost:8000/ingest -H "X-API-Key: change-me"`
6. Ask: `curl -X POST localhost:8000/ask -H "X-API-Key: change-me" -H "Content-Type: application/json" -d '{"question":"How many vacation days do I get?"}'`
7. Evaluate: `pip install httpx && API_KEY=change-me python scripts/evaluate.py`

API docs: http://localhost:8000/docs

Linux: if the API cannot reach Ollama, start Ollama with `OLLAMA_HOST=0.0.0.0` and firewall port 11434.

Not yet production: database migrations, pinned dependency lock file, per-user access control, rate limits, tracing.
/ingest rebuilds the whole index; a failure midway leaves it incomplete, so run it again.
