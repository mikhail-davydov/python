import time

from fastapi import FastAPI, HTTPException, Request
from loguru import logger  # Импортируем loguru

app = FastAPI()


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    formatted_process_time = f"{process_time:.2f}"

    # Используем логгер loguru
    logger.info(
        f"request_path={request.url.path} "
        f"method={request.method} "
        f"status_code={response.status_code} "
        f"process_time_ms={formatted_process_time}"
    )
    return response


@app.post("/users/")
async def create_user(username: str):
    logger.info(f"Попытка создания пользователя с именем: {username}")
    if len(username) < 3:
        logger.warning(f"Имя пользователя '{username}' слишком короткое.")
        # Можно также передать ошибку в лог, если нужно более детальное логирование ошибок
        logger.error(f"Validation failed for username '{username}'. Reason: Too short.")
        raise HTTPException(status_code=400, detail="Username too short")

    # ... логика создания пользователя ...

    logger.info(f"Пользователь '{username}' успешно создан.")
    return {"status": "ok", "username": username}
