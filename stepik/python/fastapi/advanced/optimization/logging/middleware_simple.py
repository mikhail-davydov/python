import logging
import time

from fastapi import FastAPI, Request

app = FastAPI()
# Настройка логгера
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                    )

logger = logging.getLogger(__name__)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    # Выполняем запрос
    response = await call_next(request)

    process_time = (time.time() - start_time) * 1000
    formatted_process_time = '{0:.2f}'.format(process_time)

    logger.info(
        f"request_path={request.url.path} "
        f"status_code={response.status_code} "
        f"process_time_ms={formatted_process_time}"
    )

    return response


@app.get("/")
async def root():
    return {"message": "Hello World"}
