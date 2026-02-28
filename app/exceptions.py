from fastapi import HTTPException, status


class BookingException(HTTPException):
    status_code = 500
    detail = ""

    def __init__(self, status_code=None, detail=None):
        if status_code is None:
            status_code = self.status_code
        if detail is None:
            detail = self.detail
        super().__init__(status_code=status_code, detail=detail)

class UserAlreadyExistsException(BookingException):
    status_code = status.HTTP_409_CONFLICT
    detail = "Пользователь уже существует"

class IncorrectEmailOrPasswordException(BookingException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Неверный email или пароль"

class TokenExpiredException(BookingException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Токен истек"

class TokenAbsentException(BookingException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Токен отсутствует"

class IncorrectTokenFormatException(BookingException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Неверный формат токена"

class UserIsNotPresentException(BookingException):
    status_code = status.HTTP_401_UNAUTHORIZED
    detail = "Пользователь не найден"

class RoomCannotBeBooked(BookingException):
    status_code = status.HTTP_409_CONFLICT
    detail = "Не осталось свободных номеров"

class BookingNotFound(BookingException):
    status_code = status.HTTP_404_NOT_FOUND
    detail = "Бронирование не найдено"

class ForbiddenToDelete(BookingException):
    status_code = status.HTTP_403_FORBIDDEN
    detail = "Нет прав на удаление бронирования"

class HotelNotFound(BookingException):
    status_code = status.HTTP_403_FORBIDDEN
    detail = "Отель не найден"