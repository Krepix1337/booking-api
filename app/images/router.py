import os
import shutil

from fastapi import APIRouter, HTTPException, UploadFile

from app.tasks.tasks import process_pic

router = APIRouter(
    prefix="/images",
    tags=["Загрузка изображений"]
)

HOTELS_DIR = "app/static/images/hotels"
ROOMS_DIR = "app/static/images/rooms"

os.makedirs(HOTELS_DIR, exist_ok=True)
os.makedirs(ROOMS_DIR, exist_ok=True)

@router.post("/hotels")
async def add_hotel_image(name: int, file: UploadFile):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Файл должен быть изображением")

    file_path = f"{HOTELS_DIR}/{name}.webp"
    with open(file_path, "wb+") as buffer:
        shutil.copyfileobj(file.file, buffer)
        process_pic.delay(file_path)

    return {"info": f"Фото отеля {name} загружено", "path": file_path}

@router.post("/rooms")
async def add_room_image(name: str, file: UploadFile):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Файл должен быть изображением")

    if "-" not in name:
        raise HTTPException(status_code=400, detail="Имя должно быть в формате 'номер_комнаты-номер_фото', например: 1-1")

    file_path = f"{ROOMS_DIR}/{name}.webp"
    with open(file_path, "wb+") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {"info": f"Фото {name}.webp загружено", "path": file_path}