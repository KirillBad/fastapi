import asyncio
import math
from fastapi import FastAPI

app = FastAPI()


@app.get("/ping")
async def ping():
    return {"status": "ok"}


@app.get("/heavy")
async def compute_heavy():
    await asyncio.sleep(0.2)
    result = sum(math.sqrt(i) for i in range(10000))
    return {"result": result}
