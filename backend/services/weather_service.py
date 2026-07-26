import httpx


async def fetch_weather(lat: float, lon: float) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "hourly": "temperature_2m,relative_humidity_2m,weathercode,precipitation_probability",
        "daily": "weathercode,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "auto",
    }
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        return response.json()


async def geocode_city(city_name: str) -> list[dict]:
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city_name, "count": 5}
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        results = data.get("results", [])
        cleaned = []
        for r in results:
            cleaned.append({
                "name": r.get("name", ""),
                "latitude": r.get("latitude", 0.0),
                "longitude": r.get("longitude", 0.0),
                "country": r.get("country", ""),
                "admin1": r.get("admin1"),
            })
        return cleaned
