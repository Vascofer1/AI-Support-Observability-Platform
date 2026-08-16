from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ServiceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None


class ServiceRead(ServiceCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class LogCreate(BaseModel):
    service_id: int
    level: str = Field(min_length=1, max_length=20)
    message: str = Field(min_length=1)
    timestamp: datetime | None = None


class LogRead(LogCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
