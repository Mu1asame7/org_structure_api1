from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional, List
from app.schemas.employee_schema import EmployeeOut


class DepartmentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    parent_id: Optional[int] = None

    @field_validator("name")
    @classmethod
    def trim_name(cls, v: str) -> str:
        return v.strip()

    @field_validator("name")
    @classmethod
    def not_empty(cls, v: str) -> str:
        if not v:
            raise ValueError("Поле не может быть пустым")
        return v


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentOut(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class DepartmentDetailOut(DepartmentOut):
    employees: List[EmployeeOut] = []
    children: List["DepartmentDetailOut"] = []


DepartmentDetailOut.model_rebuild()
