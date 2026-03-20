import os
import asyncio
import pandas as pd
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from models import WeatherData, Base

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://weather_user:weather_password@localhost:5432/weather_db")

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

async def load_data():
    csv_file = "../weatherHistory.csv"
    if not os.path.exists(csv_file):
        print(f"File {csv_file} not found!")
        return

    print(f"Loading {csv_file} into Pandas...")
    df = pd.read_csv(csv_file)
    
    df = df.rename(columns={
        "Formatted Date": "date",
        "Summary": "summary",
        "Temperature (C)": "temperature",
        "Humidity": "humidity",
        "Wind Speed (km/h)": "wind_speed",
        "Pressure (millibars)": "pressure"
    })
    
    columns_to_keep = ["date", "summary", "temperature", "humidity", "wind_speed", "pressure"]
    missing = [c for c in columns_to_keep if c not in df.columns]
    if missing:
        print(f"Missing columns: {missing}")
        return

    df = df[columns_to_keep]
    df["date"] = pd.to_datetime(df["date"], utc=True)
    
    records = df.to_dict(orient="records")
    print(f"Prepared {len(records)} records. Inserting to DB...")

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
        
    async with AsyncSessionLocal() as session:
        chunk_size = 10000
        for i in range(0, len(records), chunk_size):
            chunk = records[i:i + chunk_size]
            db_records = [WeatherData(**item) for item in chunk]
            session.add_all(db_records)
            await session.commit()
            print(f"Inserted {i + len(chunk)} / {len(records)} records...")
            
    print("Data loading complete.")

if __name__ == "__main__":
    asyncio.run(load_data())
