from fastapi import Depends, FastAPI, HTTPException, Request

app = FastAPI()

request_counts: dict[str, int] = {}


async def rate_limiter(request: Request) -> None:
    client_ip = request.client.host

    if request_counts.get(client_ip, 0) >= 2:
        raise HTTPException(status_code=429, detail="Too many requests")

    request_counts[client_ip] = request_counts.get(client_ip, 0) + 1


@app.get("/protected")
async def protected(_: None = Depends(rate_limiter)) -> dict[str, str]:
    return {"message": "ok"}
