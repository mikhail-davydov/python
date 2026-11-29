async def extract_request_data(request):
    return {
        "method": request.method,
        "headers": dict(request.headers),
        "params": dict(request.query_params),
        "content": await request.body(),
    }
