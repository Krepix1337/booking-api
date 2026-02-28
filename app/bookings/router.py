from fastapi import APIRouter, Depends

from app.bookings.dao import BookingsDAO
from app.bookings.schemas import SBooking, SBookingCreate
from app.exceptions import BookingNotFound, ForbiddenToDelete, RoomCannotBeBooked
from app.tasks.tasks import send_booking_confirmation_email
from app.users.dependencies import get_current_user
from app.users.models import Users
from fastapi_versioning import version

router = APIRouter(
    prefix="/bookings",
    tags=["Бронирования"]
)

@router.get("")
@version(1)
async def get_bookings(user: Users = Depends(get_current_user)) -> list[SBooking]:
    return await BookingsDAO.find_all(user_id=user.id)

@router.get("/{booking_id}")
@version(1)
async def get_booking(booking_id: int, user: Users = Depends(get_current_user)):
    booking = await BookingsDAO.find_by_id(booking_id)
    if not booking:
        return BookingNotFound
    if booking.user_id != user.id:
        return ForbiddenToDelete
    return booking

@router.post("/add")
@version(1)
async def add_booking(
    booking_data: SBookingCreate,
    user: Users = Depends(get_current_user)
):
    booking = await BookingsDAO.add(
        user_id=user.id,
        room_id=booking_data.room_id,
        date_from=booking_data.date_from,
        date_to=booking_data.date_to
    )
    if not booking:
        raise RoomCannotBeBooked
    booking_dict = SBooking.model_validate(booking).model_dump()
    send_booking_confirmation_email.delay(booking_dict, user.email)
    return booking_dict

@router.delete("/{booking_id}", status_code=204)
@version(1)
async def delete_booking(
    booking_id: int,
    user=Depends(get_current_user)
):
    booking = await BookingsDAO.find_by_id(booking_id)
    if not booking:
        raise BookingNotFound
    if booking.user_id != user.id:
        raise ForbiddenToDelete

    await BookingsDAO.delete(id=booking_id)
    return