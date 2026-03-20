# Weather Data Performance Optimization System

## Folder Structure
- `docker-compose.yml`: Services for Postgres, Redis, and API.
- `api/`: FastAPI Backend, models, and data loader script.
- `frontend/`: Dashboard UI HTML file.
- `load_test.py`: Async benchmark testing script.

## Setup Instructions

1. **Add your dataset**: Ensure `weatherHistory.csv` is placed in this root directory (`cloud project/weatherHistory.csv`).
2. **Start the Infrastructure**: 
   ```bash
   docker-compose up -d
   ```
3. **Load the Dataset**: Execute the ingestion script to parse and insert the data into PostgreSQL.
   ```bash
   # From root folder
   cd api
   pip install -r requirements.txt
   python data_loader.py
   ```
4. **Access the Application**:
   - Backend API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Open `frontend/index.html` in your browser.

## Load Testing
To demonstrate the performance optimizations, run the test script:
```bash
pip install aiohttp
python load_test.py
```
You will observe massive throughput improvements as the Redis cache hits take effect.
