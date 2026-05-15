from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from app.models.department import Department
from app.core.database import AsyncSession, get_db
from app.schemas.department_schema import DepartmentOut, DepartmentCreate

router = APIRouter(tags=["departments"])


@router.post("/departments", response_model=DepartmentOut)
async def create_department(
    departnemt_data: DepartmentCreate, db: AsyncSession = Depends(get_db)
):
    if departnemt_data.parent_id:
        parent = await db.get(Department, departnemt_data.parent_id)
        if not parent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Не найдено родительское подразделение",
            )

    request = select(Department).where(
        Department.name == departnemt_data.name,
        Department.parent_id == departnemt_data.parent_id,
    )

    existing = await db.execute(request)
    result = existing.scalar_one_or_none()

    if result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Подразделение уже существует",
        )

    new_department = Department(
        name=departnemt_data.name, parent_id=departnemt_data.parent_id
    )

    db.add(new_department)
    await db.commit()
    await db.refresh(new_department)
    return new_department
