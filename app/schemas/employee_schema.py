from pydantic import BaseModel, Field, field_validator
from datetime import datetime, date
from typing import Optional


class EmployeeBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=200)
    position: str = Field(..., min_length=1, max_length=200)
    hired_at: Optional[date] = None

    @field_validator("full_name", "position")
    @classmethod
    def strip_and_not_empty(cls, v: str) -> str:
        trimed = v.strip()
        if not trimed:
            raise ValueError("Поле не может быть пустым")
        return trimed
    

class EmployeeCreate(EmployeeBase):
    pass 


class EmployeeOut(EmployeeBase):
    id: int
    department_id: int
    created_at: datetime

    class Config:
        from_attrbutes = True