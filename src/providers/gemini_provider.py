from fastapi import HTTPException, status
from google import genai

from core.config import settings
from schemas import CompletionResponse


async def gemini_completion(request_text: str):
    client = genai.Client(api_key=settings.gemini_api_key)  # pyright: ignore[reportCallIssue]

    response = client.models.generate_content(
        model = "gemini-3.6-flash",
        contents = request_text
    )

    if not response:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Gemini is not available at the moment",
        )
    
    metadata = getattr(response, "usage_metadata", None)
    response_text = getattr(response, "text", "") or "No response text generated."
    
    return CompletionResponse(
        response_text=response_text,
        prompt_token_count=getattr(metadata, "prompt_token_count", 0),
        response_token_count=getattr(metadata, "candidates_token_count", 0),
        total_token_count=getattr(metadata, "total_token_count", 0)
    )    
