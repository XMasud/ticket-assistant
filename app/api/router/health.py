from fastapi import APIRouter, Request

router = APIRouter()

@router.get("/health")
async def health(request: Request):
    await request.app.state.repo.ping()
    return {"status": "ok"}