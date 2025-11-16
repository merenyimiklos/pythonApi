from pydantic import BaseModel

class ErrorResponse(BaseModel):
    code: str
    reason: str
    traceparent: str | None = None
