from fastapi import APIRouter

from app.hotels.rooms.dao import RoomsDAO

router = APIRouter(
    prefix="/hotels/{hotels_id}/rooms",
    tags=["Комнаты отелей"],
)

@router.get("")
async def get_rooms(hotel_id: int):
    rooms = await RoomsDAO.find_all(hotel_id=hotel_id)
    return rooms