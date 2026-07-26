from pydantic import BaseModel


class CurrentWeather(BaseModel):
    temperature: float
    windspeed: float
    weathercode: int
    winddirection: float
    is_day: int


class HourlyForecast(BaseModel):
    time: list[str]
    temperature_2m: list[float]
    weathercode: list[int]
    relative_humidity_2m: list[int]
    precipitation_probability: list[int]


class DailyForecast(BaseModel):
    time: list[str]
    temperature_2m_max: list[float]
    temperature_2m_min: list[float]
    weathercode: list[int]
    precipitation_probability_max: list[int]


class WeatherResponse(BaseModel):
    current_weather: CurrentWeather
    hourly: HourlyForecast
    daily: DailyForecast


class CityLocation(BaseModel):
    name: str
    latitude: float
    longitude: float
    country: str
    admin1: str | None
