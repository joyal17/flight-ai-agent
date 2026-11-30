from validators.callsign_validator import is_valid_callsign
def extract_callsign(question:str):
    words =question.upper().split()

    for word in words:
        clean_word= word.strip("?,.!']:;")
        if is_valid_callsign(clean_word):
            return clean_word

    return None