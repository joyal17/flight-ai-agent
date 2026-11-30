import re
from validators.callsign_validator import CALLSIGN_PATTERN
def extract_callsign(question:str):
    words =question.upper().split()

    for word in words:
        clean_word= word.strip("?,.!']:;")
        if re.fullmatch( CALLSIGN_PATTERN,clean_word):
            return clean_word

    return None