import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from models.schemas import CityLocation, WeatherResponse
from services.weather_service import fetch_weather, geocode_city

load_dotenv()

app = FastAPI(title="Weather API Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def health_check():
    return {"status": "ok", "service": "Weather API"}


@app.get("/api/weather", response_model=WeatherResponse)
async def get_weather(lat: float = Query(24.8607), lon: float = Query(67.0011)):
    try:
        data = await fetch_weather(lat, lon)
        return WeatherResponse(**data)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch weather data: {str(e)}")


@app.get("/api/geocode")
async def get_geocode(q: str = Query(...)):
    try:
        results = await geocode_city(q)
        if not results:
            return []
        return [CityLocation(**r) for r in results]
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch geocoding data: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host=host, port=port, reload=True)
