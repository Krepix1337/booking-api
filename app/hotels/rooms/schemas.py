from typing import Any, Optional

from pydantic import BaseModel


class SRooms(BaseModel):
    id: int
    hotel_id: int
    name: str
    description: Optional[str] = None
    price: float
    services: list[Any]
    quantity: int
    image_id: Optional[int] = None

    model_config = {
        "from_attributes": True,
    }
