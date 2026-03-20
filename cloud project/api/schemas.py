from datetime import datetime
from pydantic import BaseModel  # type: ignore
from typing import Optional

class WeatherDataSchema(BaseModel):
    id: int
    date: datetime
    summary: Optional[str]
    temperature: float
    humidity: float
    wind_speed: float
    pressure: float

    class Config:
        from_attributes = True

class PaginatedWeatherResponse(BaseModel):
    total: int
    page: int
    size: int
    data: list[WeatherDataSchema]
