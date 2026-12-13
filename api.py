import requests


class AeroplanesAPI:
    def __init__(self):
        self.nominatim_url = "https://nominatim." + "openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org" + "/api/states/all"
        self.headers = {"User-Agent": "CourseworkAeroplanesApp/1.0"}

    def get_country_bounds(self, country_name: str) -> dict | None:
        params = {
            "country": country_name,
            "format": "json",
            "limit": 1
        }
        response = requests.get(self.nominatim_url, params=params, headers=self.headers)
        response.raise_for_status()
        data = response.json()

        if not data:
            return None

        bbox = data[0]["boundingbox"]
        return {
            "country_name": country_name,
            "lamin": float(bbox[0]),
            "lamax": float(bbox[1]),
            "lomin": float(bbox[2]),
            "lomax": float(bbox[3]),
        }

    def get_aeroplanes(self, bounds: dict) -> list[dict]:
        params = {
            "lamin": bounds["lamin"],
            "lamax": bounds["lamax"],
            "lomin": bounds["lomin"],
            "lomax": bounds["lomax"],
        }
        response = requests.get(self.opensky_url, params=params, headers=self.headers)
        response.raise_for_status()
        data = response.json()

        states = data.get("states") or []
        aeroplanes = []

        for state in states:
            on_ground = state[8]
            if on_ground is False:
                callsign = state[1].strip() if state[1] else None
                aeroplanes.append({
                    "icao24": state[0],
                    "callsign": callsign,
                    "origin_country": state[2],
                    "baro_altitude": state[7],
                    "velocity": state[9],
                })

        return aeroplanes