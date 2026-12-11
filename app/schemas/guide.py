from pydantic import BaseModel, ConfigDict
from typing import Optional


class GuideCreate(BaseModel):
    full_name: str
    city: str
    contact_phone: str


class GuideUpdate(BaseModel):
    full_name: Optional[str] = None
    city: Optional[str] = None
    contact_phone: Optional[str] = None


class GuideResponse(BaseModel):
    id: int
    full_name: str
    city: str
    contact_phone: str

    model_config = ConfigDict(from_attributes=True)