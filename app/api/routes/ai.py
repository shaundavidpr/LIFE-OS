
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.security import get_current_user
from app.intelligence.orchestrator import orchestrator


router = APIRouter(prefix="/ai", tags=["AI Intelligence"])


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)
    conversation_id: str | None = None


@router.post("/chat")
def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user)
):
    try:
        result = orchestrator.process_message(
            message=request.message,
            user_id=current_user["id"],
            access_token=current_user["access_token"],
            conversation_id=request.conversation_id
        )

        return result

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="LIFE OS could not process the AI request."
        )
