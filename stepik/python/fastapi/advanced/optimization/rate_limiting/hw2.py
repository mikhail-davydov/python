from fastapi import HTTPException, Request

request_counts: dict[str, int] = {}


async def rate_limit_dependency(request: Request) -> None:
    client_ip = request.client.host

    if request_counts.get(client_ip, 0) >= 2:
        raise HTTPException(status_code=429, detail="Too many requests")

    request_counts[client_ip] = request_counts.get(client_ip, 0) + 1
