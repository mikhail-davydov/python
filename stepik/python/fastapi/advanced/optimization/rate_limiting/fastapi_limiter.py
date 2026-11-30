from fastapi import FastAPI, Depends
from fastapi_limiter.depends import RateLimiter
from pyrate_limiter import Duration, Limiter, Rate

app = FastAPI()


@app.get("/info", dependencies=[Depends(RateLimiter(limiter=Limiter(Rate(5, Duration.MINUTE * 5))))], )
async def get_info():
    return {"message": "Это защищенная информация."}


# alt

from contextlib import asynccontextmanager

import redis.asyncio as redis
from fastapi import Depends, FastAPI
from fastapi_limiter.depends import RateLimiter
from pyrate_limiter import Duration, Limiter, Rate, RedisBucket

rate_limiter = RateLimiter(limiter=Limiter(Rate(5, Duration.MINUTE * 5)))


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_client = redis.from_url("redis://localhost:6379/0")
    bucket = await RedisBucket.init([Rate(5, Duration.MINUTE * 5)], redis_client, "rate-limit:info")
    rate_limiter.limiter = Limiter(bucket)
    yield
    await redis_client.aclose()


app = FastAPI(lifespan=lifespan)


@app.get("/info", dependencies=[Depends(rate_limiter)])
async def get_info():
    return {"message": "Это защищенная информация."}
