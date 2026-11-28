import os
import time
import uuid

import aiofiles
from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import JSONResponse, StreamingResponse

app = FastAPI()

# Директория для сохранения загруженных файлов
UPLOAD_DIR = "uploaded_streams"


# --- Эндпоинт для потоковой загрузки данных ---
@app.post("/upload-raw-stream/")
async def upload_raw_stream(request: Request):
    """
    Принимает данные потоком из тела запроса
    и сохраняет их в файл с уникальным именем.
    """
    # Генерируем уникальное имя файла для каждой загрузки
    file_id = uuid.uuid4()
    # Получаем Content-Type из заголовков для расширения файла, если возможно
    content_type = request.headers.get("content-type")

    # Определяем расширение файла на основе Content-Type
    extension = ".dmg"  # По умолчанию для наших данных
    if content_type:
        if "image/jpeg" in content_type:
            extension = ".jpg"
        elif "image/png" in content_type:
            extension = ".png"
        elif "application/pdf" in content_type:
            extension = ".pdf"
        elif "text/plain" in content_type:
            extension = ".txt"
        # Можно добавить больше типов по мере необходимости

    file_path = os.path.join(UPLOAD_DIR, f"{file_id}{extension}")

    try:
        # Открываем файл для асинхронной записи в бинарном режиме ('wb')
        async with aiofiles.open(file_path, mode="wb") as f:
            # Итерируемся по асинхронному генератору request.stream()
            # Каждый 'chunk' - это часть входящих данных от клиента
            async for chunk in request.stream():
                # Асинхронно записываем полученный чанк на диск
                await f.write(chunk)

        # Возвращаем успешный ответ с информацией о сохраненном файле
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": f"File '{file_id}{extension}' uploaded successfully!",
                     "file_path": file_path}
        )
    except Exception as e:
        # В случае любой ошибки во время загрузки или записи
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error uploading file: {e}"
        )


# Определяем путь к файлу, который будем стримить
FILE_PATH = "test.dmg"


# Синхронный генератор, который выдает числа
def generate_numbers():
    for i in range(5):
        time.sleep(1)  # Имитируем некоторую работу или задержку
        yield f"Число: {i}\n"  # Каждое yield отправляет новый чанк


# --- Асинхронный генератор для потоковой передачи файла ---
async def file_streamer(file_path: str, chunk_size: int = 8192):  # Размер чанка 8KB
    """
    Асинхронный генератор, который читает файл по частям (чанками)
    и выдает их для StreamingResponse.
    """
    try:
        async with aiofiles.open(file_path, mode="rb") as f:  # Открываем файл в бинарном режиме
            while True:
                chunk = await f.read(chunk_size)  # Асинхронно читаем чанк
                if not chunk:  # Если чанк пуст, значит, достигнут конец файла
                    break
                yield chunk  # Отправляем чанк клиенту
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        pass


@app.get("/stream-large-file/")
async def stream_large_file():
    if not os.path.exists(FILE_PATH):
        # Если файл по какой-то причине отсутствует, возвращаем ошибку
        return {"error": f"File '{FILE_PATH}' not found on server. Please restart the application."}

    # Возвращаем StreamingResponse, передавая ему наш асинхронный генератор
    # media_type="application/octet-stream" говорит браузеру, что это бинарные данные (файл)
    return StreamingResponse(file_streamer(FILE_PATH), media_type="application/octet-stream")


@app.get("/stream-numbers/")
async def stream_numbers():
    # Создаем StreamingResponse, передавая ему наш генератор
    return StreamingResponse(generate_numbers(), media_type="text/plain")
