from datetime import date

from sqlalchemy import and_, func, insert, or_, select
from sqlalchemy.orm import aliased
from sqlalchemy.exc import SQLAlchemyError

from app.bookings.models import Bookings
from app.dao.base import BaseDAO
from app.database import async_session_maker, engine
from app.hotels.models import Hotels
from app.hotels.rooms.models import Rooms
from app.logger import logger


class BookingsDAO(BaseDAO):

    model = Bookings

    @classmethod
    async def find_all_with_rooms(cls, **filter_by):
        async with async_session_maker() as session:
            rooms_alias = aliased(Rooms)

            hotels_alias = aliased(Hotels)
            query = (
                select(
                    # Данные из bookings
                    Bookings.id,
                    Bookings.room_id,
                    Bookings.user_id,
                    Bookings.date_from,
                    Bookings.date_to,
                    Bookings.price,
                    Bookings.total_cost,
                    Bookings.total_days,

                    # Данные из rooms с префиксом
                    rooms_alias.name.label("room_name"),
                    rooms_alias.description.label("room_description"),
                    rooms_alias.services.label("room_services"),
                    rooms_alias.quantity.label("room_quantity"),
                    rooms_alias.image_id.label("room_image_id"),

                    # Данные из hotels (через rooms)
                    hotels_alias.id.label("hotel_id"),
                    hotels_alias.name.label("hotel_name"),
                    hotels_alias.location.label("hotel_location"),
                    hotels_alias.services.label("hotel_services"),
                    hotels_alias.room_quantity.label("hotel_room_quantity"),
                    hotels_alias.image_id.label("hotel_image_id"),
                )
                .select_from(Bookings)
                .join(rooms_alias, rooms_alias.id == Bookings.room_id)
                .join(hotels_alias, hotels_alias.id == rooms_alias.hotel_id)
            )
            if "user_id" in filter_by:
                query = query.where(Bookings.user_id == filter_by["user_id"])

            result = await session.execute(query)
            return result.mappings().all()

    @classmethod
    async def add(
            cls,
            user_id: int,
            room_id: int,
            date_from: date,
            date_to: date
    ):
        # WITH booked_rooms AS (
        # SELECT * FROM bookings
        # WHERE room_id = :room_id AND
        # (date_from >= :date_from AND date_from <= :date_to) OR
        # (date_from <= :date_from AND date_to > :date_from)
        # )
        # SELECT rooms.quantity - COUNT(booked_rooms.room_id) FROM rooms
        # LEFT JOIN booked_rooms ON booked_rooms.room_id = rooms.id
        # WHERE rooms.id = :room_id
        # GROUP BY rooms.quantity, booked_rooms.room_id
        try:
            async with async_session_maker() as session:
                booked_rooms = select(Bookings).where(
                    and_(
                        Bookings.room_id == room_id,
                        or_(
                            and_(
                                Bookings.date_from >= date_from,
                                Bookings.date_from <= date_to
                            ),
                            and_(
                                Bookings.date_from <= date_from,
                                Bookings.date_to > date_from
                            )
                        )
                    )
                ).cte("booked_rooms")
                # SELECT rooms.quantity - COUNT(booked_rooms.room_id) FROM rooms
                # LEFT JOIN booked_rooms ON booked_rooms.room_id = rooms.id
                # WHERE rooms.id = :room_id
                # GROUP BY rooms.quantity, booked_rooms.room_id

                get_rooms_left = select(
                    (Rooms.quantity - func.count(booked_rooms.c.room_id)).label("rooms_left")
                ).select_from(Rooms).join(
                    booked_rooms, booked_rooms.c.room_id == Rooms.id, isouter=True
                ).where(Rooms.id == room_id).group_by(
                    Rooms.quantity, booked_rooms.c.room_id
                )
                print(get_rooms_left.compile(engine, compile_kwargs={"literal_binds": True}))

                rooms_left = await session.execute(get_rooms_left)
                rooms_left_result = rooms_left.scalar()
                print(f"Rooms left: {rooms_left_result}")

                if rooms_left_result > 0:
                    get_price = select(Rooms.price).filter_by(id=room_id)
                    price = await session.execute(get_price)
                    price: int = price.scalar()
                    add_booking = insert(Bookings).values(
                        room_id=room_id,
                        user_id=user_id,
                        date_from=date_from,
                        date_to=date_to,
                        price=price,
                    ).returning(Bookings)

                    new_booking = await session.execute(add_booking)
                    await session.commit()
                    return new_booking.scalar()
                else:
                    return None
        except (SQLAlchemyError, Exception) as e:
            if isinstance(e, SQLAlchemyError):
                msg = "Database exc"
            elif isinstance(e, Exception):
                msg = "Unknown exc"
            msg += ": Cannot add booking"
            extra = {
                "user_id": user_id,
                "room_id": room_id,
                "date_from": date_from,
                "date_to": date_to,
            }
            logger.error(msg, extra=extra, exc_info=True)