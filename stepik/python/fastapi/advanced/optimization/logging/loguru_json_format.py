import sys
import time

from fastapi import FastAPI, Request, HTTPException
from loguru import logger

app = FastAPI()

# Удаляем стандартный обработчик, чтобы избежать дублирования или использовать только нашу конфигурацию
logger.remove()

# Добавляем обработчик, который выводит логи в формате JSON в stderr (консоль)
# Вы можете указать другой файл вместо sys.stderr, если хотите записывать в файл.
logger.add(sys.stderr, format="{message}", serialize=True, level="INFO")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000

    # Логируем запрос в JSON формате
    logger.info({
        "event": "request",
        "request_path": str(request.url.path),
        # URL может быть сложным объектом, лучше преобразовать в строку
        "method": request.method,
        "status_code": response.status_code,
        "process_time_ms": f"{process_time:.2f}"
    })
    return response


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/users/")
async def create_user(username: str):
    # logger.info теперь будет выводить JSON
    logger.info({"event": "user_creation_attempt", "username": username})

    if len(username) < 3:
        logger.warning(
            {"event": "user_creation_failed", "username": username, "reason": "too_short"})
        raise HTTPException(status_code=400, detail="Username too short")

    # ... логика создания пользователя ...

    logger.info({"event": "user_creation_success", "username": username})
    return {"status": "ok", "username": username}
