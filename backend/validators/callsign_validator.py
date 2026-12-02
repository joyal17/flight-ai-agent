import re
CALLSIGN_PATTERN = r"^[A-Z]{2,3}[0-9]{1,4}[A-Z]{0,2}$"

def is_valid_callsign(callsign: str) ->bool:
    return re.fullmatch(CALLSIGN_PATTERN, callsign) is not None

# def normalize_callsign(callsign: str) -> str:
#     return callsign.strip().upper()