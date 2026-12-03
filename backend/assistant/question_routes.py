from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from assistant.question_service import extract_callsign
from assistant.opensky_service import get_flight_by_callsign

router =APIRouter()

class QuestionRequest(BaseModel):
    question: str


@router.post("/ask")
async def ask(request: QuestionRequest):
    callsign= extract_callsign(request.question)

    if callsign is None:
        return {
            "message": "I couldn't identify a flight callsign."
        }
    try:
        flight_data= await get_flight_by_callsign(callsign)
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Opensky service is unavailable"
        )


    if flight_data is None:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )


    return {
        "question" : request.question,
        
        "flight" : flight_data
    }