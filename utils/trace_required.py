from fastapi import Header, HTTPException
from utils.error_response import ErrorResponse

async def require_traceparent(traceparent: str = Header(...)):
    """
    Kötelező header ellenőrzése.
    Ha nincs traceparent, az API 400-at dob.
    """
    if not traceparent:
        raise HTTPException(
            status_code=400,
            detail=ErrorResponse(
                code="TRACEPARENT_MISSING",
                reason="traceparent header is required"
            ).dict()
        )
    return traceparent
