import time
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # add your real domain after deploying
    allow_methods=["GET"],
)

BASE_URL = "https://api.mcsrranked.com"
cache = {}
TTL = 300  # seconds

@app.get("/api/mcsr/{username}")
async def get_profile(username: str):
    key = username.lower()
    now = time.time()
    if key in cache and now - cache[key][0] < TTL:
        return cache[key][1]

    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(f"{BASE_URL}/users/{username}")

    if r.status_code == 404:
        raise HTTPException(status_code=404, detail="Player not found")
    if r.status_code != 200:
        raise HTTPException(status_code=502, detail="Upstream API error")

    data = r.json()
    cache[key] = (now, data)
    return data