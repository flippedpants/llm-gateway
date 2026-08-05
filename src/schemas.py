from pydantic import BaseModel


class CompletionRequest(BaseModel):
    content: str

class CompletionResponse(BaseModel):
    response_text: str
    prompt_token_count: int
    response_token_count: int
    total_token_count: int

class NewUserRequest(BaseModel):
    name: str
    email: str | None = None
    password: str