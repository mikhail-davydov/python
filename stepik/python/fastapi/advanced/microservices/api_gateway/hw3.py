from fastapi import Response


def make_gateway_response(upstream) -> Response:
    return Response(
        content=upstream.content,
        status_code=upstream.status_code,
        headers=upstream.headers,
    )
