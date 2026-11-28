import os

import aiofiles
from fastapi import FastAPI, UploadFile, File, HTTPException, status

app = FastAPI()

# Создаем директорию для файлов, если её нет
if not os.path.exists("validated_files"):
    os.makedirs("validated_files")

# --- Конфигурация для валидации размера ---
MAX_FILE_SIZE_MB = 5  # Максимальный размер файла в мегабайтах
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024  # Переводим в байты для точного сравнения

if not os.path.exists("mime_validated_files"):
    os.makedirs("mime_validated_files")

# --- Конфигурация для валидации MIME-типа ---
# Разрешенные MIME-типы для загрузки (например, только JPEG и PNG изображения)
ALLOWED_IMAGE_MIME_TYPES = ["image/jpeg", "image/png"]

if not os.path.exists("extension_validated_files"):
    os.makedirs("extension_validated_files")

# --- Конфигурация для валидации расширения ---
# Разрешенные расширения файлов (в нижнем регистре для регистронезависимой проверки)
ALLOWED_FILE_EXTENSIONS = [".jpg", ".jpeg", ".png"]


# ------------------------------------------

@app.post("/upload_validate_extension/")
async def upload_file_validate_extension(file: UploadFile = File(...)):
    """
    Загружает файл с валидацией по расширению.
    """
    # 1. Получаем расширение файла
    # os.path.splitext(path) возвращает кортеж (root, ext)
    # Например: ("my_document", ".pdf") или ("image", ".jpeg")
    # Приводим имя файла к нижнему регистру для регистронезависимой проверки
    filename_lower = file.filename.lower()
    file_extension = os.path.splitext(filename_lower)[1]

    # 2. Проверка расширения файла
    if file_extension not in ALLOWED_FILE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            # Обычно 400 Bad Request, если расширение не соответствует ожидаемому
            detail=f"Unsupported file extension: '{file_extension}'. Only {', '.join(ALLOWED_FILE_EXTENSIONS)} are allowed."
        )

    # 3. Определение пути сохранения файла
    file_location = os.path.join("extension_validated_files", file.filename)

    # 4. Сохранение файла на диск (по частям)
    try:
        async with aiofiles.open(file_location, "wb") as out_file:
            chunk_size = 1024 * 1024  # 1 МБ
            while content := await file.read(chunk_size):
                await out_file.write(content)

        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "File uploaded and extension validated successfully."
        }
    except Exception as e:
        # Если произошла ошибка при сохранении, удаляем частичный файл
        if os.path.exists(file_location):
            os.remove(file_location)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during file upload: {e}"
        )


@app.post("/upload_validate_mime/")
async def upload_file_validate_mime(file: UploadFile = File(...)):
    """
    Загружает файл с валидацией по MIME-типу.
    """
    # 1. Проверка MIME-типа
    if file.content_type not in ALLOWED_IMAGE_MIME_TYPES:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            # Статус 415 для неподдерживаемого медиа-типа
            detail=f"Unsupported file type: '{file.content_type}'. Only {', '.join(ALLOWED_IMAGE_MIME_TYPES)} are allowed."
        )

    # 2. Определение пути сохранения файла (не забудьте об изменении имени!)
    file_location = os.path.join("mime_validated_files", file.filename)

    # 3. Сохранение файла на диск (по частям)
    try:
        async with aiofiles.open(file_location, "wb") as out_file:
            chunk_size = 1024 * 1024  # 1 МБ
            while content := await file.read(chunk_size):
                await out_file.write(content)

        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "File uploaded and MIME type validated successfully."
        }
    except Exception as e:
        # Если произошла ошибка при сохранении, удаляем частичный файл
        if os.path.exists(file_location):
            os.remove(file_location)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during file upload: {e}"
        )


@app.post("/upload_validate_size/")
async def upload_file_validate_size(file: UploadFile = File(...)):
    """
    Загрузка файла с валидацией максимального размера.
    Если размер известен заранее — проверяем сразу.
    Дополнительно проверяем фактически прочитанный размер при чтении по чанкам.
    """

    # Внимание: имя файла должно быть санировано или сгенерировано уникальное!
    # Здесь используется оригинальное имя только для простоты примера.
    file_location = os.path.join("validated_files", file.filename)

    # Проверка размера файла
    file_size = getattr(file, "size", None)
    if file_size is not None and file_size > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Max size is {MAX_FILE_SIZE_MB}MB."
        )

    current_size = 0  # Переменная для отслеживания текущего прочитанного размера
    chunk_size = 1024 * 1024  # Размер чанка для чтения (1 МБ)

    try:
        # Открываем файл для асинхронной записи на диск
        async with aiofiles.open(file_location, "wb") as out_file:
            while True:
                # Читаем файл по частям
                content = await file.read(chunk_size)
                if not content:
                    break

                current_size += len(content)

                # Контролируем фактический размер
                if current_size > MAX_FILE_SIZE_BYTES:
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail=f"File too large. Max size is {MAX_FILE_SIZE_MB}MB."
                    )

                await out_file.write(content)

        # Если все чанки успешно записаны и лимит не был превышен
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "size_bytes": current_size,
            "message": "File uploaded and size validated successfully."
        }

    except HTTPException:
        # Если HTTPException был поднят из-за размера файла,
        # нам нужно удалить частично загруженный файл и повторно выбросить исключение,
        # чтобы FastAPI мог его обработать и отправить клиенту.
        if os.path.exists(file_location):
            os.remove(file_location)
        raise

    except Exception as e:
        # Общая обработка других возможных ошибок (например, проблем с диском)
        if os.path.exists(file_location):
            os.remove(file_location)  # Удаляем неполный файл
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred during file upload: {e}"
        )
