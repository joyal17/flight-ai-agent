from integrations.opensky.client import get_all_flights
from integrations.opensky.parser import parse_state
    
async def get_flight_by_callsign(callsign:str):
    data =await get_all_flights()
    states=data["states"]
    for state in states:
        parsed_state=parse_state(state)
        if parsed_state["callsign"] is not None and parsed_state["callsign"].upper() ==callsign.upper():
            return parsed_state
       
    return None
