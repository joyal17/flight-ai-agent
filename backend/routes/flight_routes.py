from fastapi import APIRouter, HTTPException

from services.opensky_service import (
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
async def flight(callsign: str):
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