from datetime import date
from typing import List

from fastapi import APIRouter, Query
from fastapi_cache.decorator import cache
from pydantic import TypeAdapter
from sqlalchemy import and_, func, select

from app.bookings.models import Bookings
from app.database import async_session_maker
from app.hotels.dao import HotelsDAO
from app.hotels.rooms.models import Rooms
from app.hotels.schemas import SHotel

router = APIRouter(
    prefix="/hotels",
    tags=["Отели"]
)

@router.get("")
async def get_hotels(
    location: str = Query(None),
    date_from: date = Query(None),
    date_to: date = Query(None)
):
    if location:
        hotels = await HotelsDAO.find_all(location=location)
    else:
        hotels = await HotelsDAO.find_all()

    result = []

    if not hotels:
        adapter = TypeAdapter(List[SHotel])
        hotels_json = adapter.validate_python(result)
        return hotels_json

    async with async_session_maker() as session:
        for hotel in hotels:
            if date_from and date_to:
                booked_rooms = (
                    select(Bookings)
                    .join(Rooms, Bookings.room_id == Rooms.id)
                    .where(
                        and_(
                            Rooms.hotel_id == hotel.id,
                            Bookings.date_from < date_to,
                            Bookings.date_to > date_from,
                        )
                    )
                    .cte("booked_rooms")
                )

                query = (
                    select(
                        (func.sum(Rooms.quantity) - func.count(booked_rooms.c.id)).label("rooms_left")
                    )
                    .select_from(Rooms)
                    .outerjoin(booked_rooms, booked_rooms.c.room_id == Rooms.id)
                    .where(Rooms.hotel_id == hotel.id)
                )

                res = await session.execute(query)
                rooms_left = res.scalar()
                if rooms_left is None:
                    rooms_left = 0
                rooms_left = max(rooms_left, 0)
            else:
                rooms_left = hotel.room_quantity

            result.append({
                "id": hotel.id,
                "name": hotel.name,
                "location": hotel.location,
                "services": hotel.services,
                "room_quantity": hotel.room_quantity,
                "image_id": hotel.image_id,
                "rooms_left": rooms_left,
            })
    
    adapter = TypeAdapter(List[SHotel])
    hotels_json = adapter.validate_python(result)
    return hotels_json
