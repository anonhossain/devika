# import asyncio
# import httpx

# TARGET_URL = "http://localhost:8000/upper_body_size"
# TOTAL_REQUESTS = 100
# CONCURRENT_REQUESTS = 10

# TEST_PAYLOAD = {
#     "height": 175.0,
#     "weight": 75.0,
#     "body_type": "regular",
#     "fitting_style": "regular"
# }

# async def test_upper_body(client):
#     # Sends the request just like self.client.post inside Locust
#     response = await client.post(TARGET_URL, json=TEST_PAYLOAD)
#     print(f"Status: {response.status_code} | Size: {response.json().get('calculated_size')}")

# async def main():
#     async with httpx.AsyncClient() as client:
#         # Create all requests to run at the exact same moment
#         tasks = [test_upper_body(client) for _ in range(TOTAL_REQUESTS)]
#         await asyncio.gather(*tasks)

# if __name__ == "__main__":
#     asyncio.run(main())


import asyncio
import httpx

TARGET_URL = "http://10.10.29.164:8080/upper_body_size"
TOTAL_REQUESTS = 10
CONCURRENT_REQUESTS = 5  # Enforced via the Semaphore below

TEST_PAYLOAD = {
    "height": 175.0,
    "weight": 75.0,
    "body_type": "regular",
    "fitting_style": "regular"
}

async def test_upper_body(client, semaphore):
    # The semaphore acts as a gatekeeper, allowing only 10 workers through at a time
    async with semaphore:
        response = await client.post(TARGET_URL, json=TEST_PAYLOAD)
        print(f"Status: {response.status_code} | Size: {response.json().get('calculated_size')}")

async def main():
    # Initialize the semaphore with your concurrent limit
    semaphore = asyncio.Semaphore(CONCURRENT_REQUESTS)
    
    # Increase httpx limits so the client pool doesn't bottle-neck your requests
    limits = httpx.Limits(max_keepalive_connections=CONCURRENT_REQUESTS, max_connections=TOTAL_REQUESTS)
    
    async with httpx.AsyncClient(limits=limits) as client:
        # Pass the semaphore down to each task
        tasks = [test_upper_body(client, semaphore) for _ in range(TOTAL_REQUESTS)]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())