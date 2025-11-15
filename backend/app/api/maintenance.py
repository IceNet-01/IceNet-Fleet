"""
Maintenance API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.core.database import get_db
from app.models.maintenance import MaintenanceRecord, MaintenanceSchedule
from app.schemas.maintenance import (
    MaintenanceRecordCreate, MaintenanceRecordUpdate, MaintenanceRecordResponse,
    MaintenanceScheduleCreate, MaintenanceScheduleUpdate, MaintenanceScheduleResponse
)

router = APIRouter(prefix="/maintenance", tags=["maintenance"])


# Maintenance Records
@router.get("/records", response_model=List[MaintenanceRecordResponse])
async def get_maintenance_records(
    vehicle_id: int = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get maintenance records"""
    query = select(MaintenanceRecord)
    if vehicle_id:
        query = query.where(MaintenanceRecord.vehicle_id == vehicle_id)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.post("/records", response_model=MaintenanceRecordResponse, status_code=status.HTTP_201_CREATED)
async def create_maintenance_record(
    record_data: MaintenanceRecordCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new maintenance record"""
    record = MaintenanceRecord(**record_data.model_dump())
    db.add(record)
    await db.flush()
    await db.refresh(record)
    return record


@router.patch("/records/{record_id}", response_model=MaintenanceRecordResponse)
async def update_maintenance_record(
    record_id: int,
    record_data: MaintenanceRecordUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a maintenance record"""
    query = select(MaintenanceRecord).where(MaintenanceRecord.id == record_id)
    result = await db.execute(query)
    record = result.scalar_one_or_none()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    update_data = record_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(record, field, value)

    await db.flush()
    await db.refresh(record)
    return record


@router.delete("/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_maintenance_record(
    record_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a maintenance record"""
    query = select(MaintenanceRecord).where(MaintenanceRecord.id == record_id)
    result = await db.execute(query)
    record = result.scalar_one_or_none()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    await db.delete(record)


# Maintenance Schedules
@router.get("/schedules", response_model=List[MaintenanceScheduleResponse])
async def get_maintenance_schedules(
    vehicle_id: int = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get maintenance schedules"""
    query = select(MaintenanceSchedule)
    if vehicle_id:
        query = query.where(MaintenanceSchedule.vehicle_id == vehicle_id)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.post("/schedules", response_model=MaintenanceScheduleResponse, status_code=status.HTTP_201_CREATED)
async def create_maintenance_schedule(
    schedule_data: MaintenanceScheduleCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new maintenance schedule"""
    schedule = MaintenanceSchedule(**schedule_data.model_dump())
    db.add(schedule)
    await db.flush()
    await db.refresh(schedule)
    return schedule


@router.patch("/schedules/{schedule_id}", response_model=MaintenanceScheduleResponse)
async def update_maintenance_schedule(
    schedule_id: int,
    schedule_data: MaintenanceScheduleUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a maintenance schedule"""
    query = select(MaintenanceSchedule).where(MaintenanceSchedule.id == schedule_id)
    result = await db.execute(query)
    schedule = result.scalar_one_or_none()

    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")

    update_data = schedule_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(schedule, field, value)

    await db.flush()
    await db.refresh(schedule)
    return schedule


@router.delete("/schedules/{schedule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_maintenance_schedule(
    schedule_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a maintenance schedule"""
    query = select(MaintenanceSchedule).where(MaintenanceSchedule.id == schedule_id)
    result = await db.execute(query)
    schedule = result.scalar_one_or_none()

    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")

    await db.delete(schedule)
