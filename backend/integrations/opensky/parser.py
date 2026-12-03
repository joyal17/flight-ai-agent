def parse_state(state):
    callsign = (state[1] or "").strip() or None
    return {
                "icao24": state[0],
                "callsign": callsign,
                "country": state[2],
                "longitude": state[5],
                "latitude": state[6],
                "altitude": state[7],
                "on_ground": state[8],
                "speed_mps": state[9],
                "heading": state[10]
                    }