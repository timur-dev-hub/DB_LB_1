from pydantic import BaseModel, ConfigDict

from datetime import date, datetime

class ClientCreate(BaseModel):
    name: str
    surname: str
    phone: str
    email: str | None
    date_of_birth: date

class ClientsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    surname: str
    phone: str
    email: str | None = None
    date_of_birth: date
    created_at: datetime


