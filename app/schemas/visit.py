from pydantic import BaseModel, ConfigDict

from datetime import  datetime




class VisitResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    subscription_id: int
    visited_at: datetime

