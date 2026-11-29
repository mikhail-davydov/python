async def category_exists(client, base_url, category_id):
    url = f"{base_url.rstrip('/')}/categories/{category_id}"
    response = await client.get(url)
    return response.status_code == 200
