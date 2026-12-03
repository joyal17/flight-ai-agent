from fastapi import APIRouter, HTTPException ,Path
from validators.callsign_validator import CALLSIGN_PATTERN
from assistant.opensky_service import (
    get_all_flights,
    get_flight_by_callsign
)

router = APIRouter()

@router.get("/flights")
async def flights():
    try:
        return await get_all_flights()
    except Exception:
        raise HTTPException(
            status_code =503,
            detail="Opensky service is unavailable"
        )


@router.get("/flight/{callsign}")
async def flight(callsign: str = Path(
    min_length=3,
    max_length=8,
    pattern=CALLSIGN_PATTERN)):
    try:
       flight_data=await get_flight_by_callsign(callsign)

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

    return flight_data