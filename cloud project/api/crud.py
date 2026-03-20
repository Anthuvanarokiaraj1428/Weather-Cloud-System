import json
from datetime import datetime
from sqlalchemy import select, func, desc
from sqlalchemy.ext.asyncio import AsyncSession
from models import WeatherData
from schemas import WeatherDataSchema

async def get_latest_weather(db: AsyncSession):
    stmt = select(WeatherData).order_by(desc(WeatherData.date)).limit(1)
    result = await db.execute(stmt)
    return result.scalars().first()

async def get_monthly_average(db: AsyncSession, month: int):
    # Depending on DB, extracting month differs. Postgres: EXTRACT(MONTH FROM date)
    stmt = select(func.avg(WeatherData.temperature)).where(func.extract('month', WeatherData.date) == month)
    result = await db.execute(stmt)
    return result.scalar()

async def get_hottest_records(db: AsyncSession, limit: int = 5):
    stmt = select(WeatherData).order_by(desc(WeatherData.temperature)).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

async def search_weather(db: AsyncSession, start_date: datetime, end_date: datetime, skip: int = 0, limit: int = 100):
    stmt = select(WeatherData).where(
        WeatherData.date >= start_date,
        WeatherData.date <= end_date
    ).order_by(WeatherData.date).offset(skip).limit(limit)
    
    count_stmt = select(func.count(WeatherData.id)).where(
        WeatherData.date >= start_date,
        WeatherData.date <= end_date
    )
    
    result = await db.execute(stmt)
    total_result = await db.execute(count_stmt)
    
    return result.scalars().all(), total_result.scalar()
