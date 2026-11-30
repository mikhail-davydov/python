from fastapi import Request


def get_rate_limit_key(request: Request) -> str:
    return f"rate:{request.client.host}"
