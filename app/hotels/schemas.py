from typing import Any

from pydantic import BaseModel


class SHotel(BaseModel):
    id: int
    name: str
    location: str
    services: list[Any]
    room_quantity: int
    image_id: int
    rooms_left: int

    model_config = {
        "from_attributes": True,
    }
