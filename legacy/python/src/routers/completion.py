import json

from fastapi import APIRouter, Depends

from dependencies.api_auth import get_user
from providers.gemini_provider import gemini_completion
from schemas import CompletionRequest, CompletionResponse

router = APIRouter()

@router.post("/chat/completions")
async def text_completion(req: CompletionRequest, user_id = Depends(get_user)):
    req_content = req.model_dump()["content"]

    gemini_response = await gemini_completion(req_content)

    # gemin_response_json = gemini_response.model_dump_json()  # pyright: ignore[reportAttributeAccessIssue]

    return gemini_response
