from typing import Optional
from schema import APIResponse
from fastapi.responses import JSONResponse
from datetime import datetime,UTC

def build_response(
        status_code: int, 
        message:str, 
        data: None,
        error: Optional[str] = None,
        path:str = ""
    )-> JSONResponse:

    body = APIResponse(
        statusCode=status_code,
        message = message,
        error=error,
        data=data,
        timestamp=datetime.now(UTC),
        path=path
    )

    return JSONResponse(
        status_code=status_code,
        content=body.model_dump(mode="json")
    )
   