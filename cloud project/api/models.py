from sqlalchemy import Column, Integer, String, Float, DateTime, Index
from database import Base

class WeatherData(Base):
    __tablename__ = "weather_data"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime(timezone=True), nullable=False)
    summary = Column(String, nullable=True)
    temperature = Column(Float, nullable=False)
    humidity = Column(Float, nullable=False)
    wind_speed = Column(Float, nullable=False)
    pressure = Column(Float, nullable=False)

# Add performance indexes
Index('idx_weather_date', WeatherData.date)
Index('idx_weather_temp', WeatherData.temperature)
