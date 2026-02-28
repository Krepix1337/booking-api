from datetime import date

from fastapi import APIRouter, Depends, Query, Request, Response
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from app.bookings.dao import BookingsDAO
from app.bookings.router import get_bookings
from app.exceptions import HotelNotFound
from app.hotels.dao import HotelsDAO
from app.hotels.rooms.dao import RoomsDAO
from app.hotels.router import get_hotels
from app.users.dependencies import get_current_user, get_current_user_optional
from app.users.models import Users

router = APIRouter(
    prefix="/pages",
    tags=["Фронтенд"]
)

templates = Jinja2Templates(directory="app/templates")

@router.get("/hotels")
async def get_hotels_page(
        request: Request,
        hotels=Depends(get_hotels),
        current_user=Depends(get_current_user_optional)
):
    return templates.TemplateResponse(
        name="hotels.html",
        context={
            "request": request,
            "hotels": hotels,
            "current_user": current_user
        }
    )

@router.get("/login")
async def get_login_page(request: Request):
    return templates.TemplateResponse(
        name="login.html",
        context={"request": request}
    )

@router.get("/register")
async def get_register_page(request: Request):
    return templates.TemplateResponse(
        name="register.html",
        context={"request": request}
    )


@router.get("/bookings")
async def get_bookings_page(
        request: Request,
        current_user: Users = Depends(get_current_user)
):
    if not current_user:
        return RedirectResponse(url="/pages/login", status_code=303)

    bookings = await BookingsDAO.find_all_with_rooms(user_id=current_user.id)

    for booking in bookings:
        print("Бронь из БД:", dict(booking))

    return templates.TemplateResponse(
        name="bookings.html",
        context={
            "request": request,
            "bookings": bookings,
            "current_user": current_user
        }
    )

@router.get("/logout")
async def logout_page(request: Request, response: Response):
    response = RedirectResponse(url="/pages/hotels", status_code=303)
    response.delete_cookie(key="booking_access_token")
    return response

@router.get("/hotels/{hotel_id}/rooms")
async def get_rooms_page(
    request: Request,
    hotel_id: int,
    date_from: date = Query(...),
    date_to: date = Query(...)
):
    hotel = await HotelsDAO.find_by_id(hotel_id)
    if not hotel:
        raise HotelNotFound

    rooms = await RoomsDAO.find_all(hotel_id=hotel_id)
    return templates.TemplateResponse(
        name="rooms.html",
        context={
            "request": request,
            "hotel": hotel,
            "rooms": rooms,
            "date_from": date_from,
            "date_to": date_to
        }
    )