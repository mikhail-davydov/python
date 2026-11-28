import os

import aiofiles
from aiofiles.os import path
from fastapi import FastAPI, UploadFile, File

app = FastAPI()

# Создаем директорию для файлов, если её нет
if not os.path.exists("files"):
    os.makedirs("files")

if not os.path.exists("uploaded_multiple_files"):
    os.makedirs("uploaded_multiple_files")


@app.post("/upload_multiple_files/")
async def create_upload_files(files: list[UploadFile] = File(...)):
    """
    Принимает несколько загруженных файлов и сохраняет их на диск.
    Возвращает информацию о каждом сохраненном файле.
    """
    response_info = []

    # Итерируем по каждому загруженному файлу в списке
    for file in files:
        # Здесь мы используем оригинальное имя для простоты примера.
        file_location = os.path.join("uploaded_multiple_files", file.filename)

        try:
            # Асинхронно открываем файл для записи
            async with aiofiles.open(file_location, "wb") as out_file:
                # Читаем содержимое файла по частям (чанками)
                chunk_size = 1024 * 1024  # 1 МБ
                while content := await file.read(chunk_size):
                    await out_file.write(content)  # Асинхронная запись чанка

            response_info.append({
                "filename": file.filename,
                "content_type": file.content_type,
                "size_bytes": await path.getsize(file_location),  # Получаем размер сохраненного файла
                "status": "saved"
            })
        except Exception as e:
            response_info.append({
                "filename": file.filename,
                "status": "error",
                "message": f"Could not save file: {e}"
            })
        finally:
            # Важно: всегда закрывайте file.file, если вы читаете его вручную
            # UploadFile автоматически закрывает его при завершении запроса,
            # но явное закрытие иногда может быть полезно, если вы закончили с ним раньше.
            await file.close()

    return {"uploaded_files": response_info}


@app.post("/uploadfile_async_save/")
async def create_upload_file_async_save(file: UploadFile = File(...)):
    """
    Асинхронно сохраняет загруженный файл на диск, читая его по частям.
    """
    # В реальном приложении всегда следует санировать file.filename
    # или генерировать уникальное имя.
    file_location = f"files/{file.filename}"

    try:
        # Открываем файл асинхронно с помощью aiofiles
        async with aiofiles.open(file_location, "wb") as out_file:
            # Читаем файл по частям (чанками), например, по 1 МБ
            chunk_size = 1024 * 1024
            while content := await file.read(chunk_size):  # Асинхронное чтение из UploadFile
                await out_file.write(content)  # Асинхронная запись чанка в файл

        return {"info": f"file '{file.filename}' saved at '{file_location}'"}
    except Exception as e:
        return {"error": f"Could not save file: {e}"}


@app.post("/read_chunks/")
async def read_file_chunks(file: UploadFile = File(...)):
    """
    Читает загруженный файл по частям и подсчитывает его общий размер.
    """
    total_bytes = 0
    chunk_size = 1024 * 1024  # Читаем по 1 МБ за раз

    while True:
        # Асинхронно читаем следующую порцию данных
        chunk = await file.read(chunk_size)
        if not chunk:  # Если chunk пустой, значит, файл прочитан до конца
            break

        # Обработка каждого чанка, например, запись в другое место или подсчет размера
        total_bytes += len(chunk)
        print(f"Received chunk of {len(chunk)} bytes")

    return {"message": f"File '{file.filename}' processed. Total size: {total_bytes} bytes."}


@app.post("/uploadfile/")
async def create_upload_file(file: UploadFile = File(...)):
    """
    Принимает загруженный файл и возвращает его имя и тип содержимого.
    """
    return {"filename": file.filename, "content_type": file.content_type}
