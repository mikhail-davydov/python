from fastapi import HTTPException


async def ensure_category(client, url):
    response = await client.get(url)

    if response.status_code == 404:
        raise HTTPException(status_code=400, detail="Invalid category_id")
    if response.status_code >= 500:
        raise HTTPException(status_code=503, detail="Categories service unavailable")

    return True
