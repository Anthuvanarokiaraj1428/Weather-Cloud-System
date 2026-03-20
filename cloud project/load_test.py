import asyncio
import aiohttp # type: ignore
import time

BASE_URL = "http://localhost:8000"

async def fetch(session, url):
    start = time.perf_counter()
    try:
        async with session.get(url) as response:
            await response.read()
            cache_status = response.headers.get("X-Cache", "MISS")
            status = response.status
    except Exception as e:
        status = 500
        cache_status = "ERROR"
    end = time.perf_counter()
    return end - start, status, cache_status

async def worker(name, session, url, num_requests, results):
    for _ in range(num_requests):
        lat, status, cache = await fetch(session, url) # type: ignore
        results.append((lat, status, cache))

async def run_load_test(endpoint, concurrency=50, num_requests=1000):
    url = f"{BASE_URL}{endpoint}"
    print(f"Testing {url} with {concurrency} concurrent workers, {num_requests} total requests...")
    
    reqs_per_worker = num_requests // concurrency
    results = []
    
    start_time = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = [worker(f"w-{i}", session, url, reqs_per_worker, results) for i in range(concurrency)]
        await asyncio.gather(*tasks)
    total_time = time.time() - start_time
    
    latencies = [r[0] for r in results if r[1] == 200]
    errors = len([r for r in results if r[1] != 200])
    hits = len([r for r in results if r[2] == "HIT"])
    
    if not latencies:
        print("All requests failed!")
        return

    latencies.sort()
    avg_lat = sum(latencies) / len(latencies)
    p50 = latencies[int(len(latencies) * 0.50)]
    p95 = latencies[int(len(latencies) * 0.95)]
    p99 = latencies[int(len(latencies) * 0.99)]
    
    throughput = len(results) / total_time
    hit_rate = (hits / len(results)) * 100
    error_rate = (errors / len(results)) * 100
    
    print("\n--- TEST RESULTS ---")
    print(f"Total Requests: {len(results)}")
    print(f"Total Time: {total_time:.2f}s")
    print(f"Throughput: {throughput:.2f} req/s")
    print(f"Error Rate: {error_rate:.2f}%")
    print(f"Cache Hit Rate: {hit_rate:.2f}%")
    print(f"Latency Avg: {avg_lat*1000:.2f}ms")
    print(f"Latency p50: {p50*1000:.2f}ms")
    print(f"Latency p95: {p95*1000:.2f}ms")
    print(f"Latency p99: {p99*1000:.2f}ms")

if __name__ == "__main__":
    print("Beginning Load Testing...")
    asyncio.run(run_load_test("/weather/current", concurrency=50, num_requests=2000))
    print("\n-----------------------\n")
    asyncio.run(run_load_test("/weather/monthly-average?month=7", concurrency=50, num_requests=2000))
