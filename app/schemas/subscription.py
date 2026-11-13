from pydantic import BaseModel, ConfigDict

from datetime import date

class SubscriptionCreate(BaseModel):
    phone: str
    number_of_days: int
    price: float


class SubscriptionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    start_date: date
    end_date: date
    purchase_price: float

