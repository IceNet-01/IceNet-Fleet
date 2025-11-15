"""
Reminder API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from datetime import datetime
from app.core.database import get_db
from app.models.reminder import Reminder
from app.schemas.reminder import ReminderCreate, ReminderUpdate, ReminderResponse

router = APIRouter(prefix="/reminders", tags=["reminders"])


@router.get("", response_model=List[ReminderResponse])
async def get_reminders(
    vehicle_id: Optional[int] = None,
    active_only: bool = True,
    overdue_only: bool = False,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get reminders"""
    query = select(Reminder)

    if vehicle_id:
        query = query.where(Reminder.vehicle_id == vehicle_id)
    if active_only:
        query = query.where(Reminder.is_active == True)
    if overdue_only:
        query = query.where(
            Reminder.due_date < datetime.utcnow(),
            Reminder.is_completed == False
        )

    query = query.order_by(Reminder.due_date).offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{reminder_id}", response_model=ReminderResponse)
async def get_reminder(
    reminder_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific reminder"""
    query = select(Reminder).where(Reminder.id == reminder_id)
    result = await db.execute(query)
    reminder = result.scalar_one_or_none()

    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")

    return reminder


@router.post("", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
async def create_reminder(
    reminder_data: ReminderCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new reminder"""
    reminder = Reminder(**reminder_data.model_dump())
    db.add(reminder)
    await db.flush()
    await db.refresh(reminder)
    return reminder


@router.patch("/{reminder_id}", response_model=ReminderResponse)
async def update_reminder(
    reminder_id: int,
    reminder_data: ReminderUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a reminder"""
    query = select(Reminder).where(Reminder.id == reminder_id)
    result = await db.execute(query)
    reminder = result.scalar_one_or_none()

    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")

    update_data = reminder_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(reminder, field, value)

    await db.flush()
    await db.refresh(reminder)
    return reminder


@router.delete("/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_reminder(
    reminder_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a reminder"""
    query = select(Reminder).where(Reminder.id == reminder_id)
    result = await db.execute(query)
    reminder = result.scalar_one_or_none()

    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")

    await db.delete(reminder)


@router.post("/{reminder_id}/complete", response_model=ReminderResponse)
async def complete_reminder(
    reminder_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Mark reminder as completed"""
    query = select(Reminder).where(Reminder.id == reminder_id)
    result = await db.execute(query)
    reminder = result.scalar_one_or_none()

    if not reminder:
        raise HTTPException(status_code=404, detail="Reminder not found")

    reminder.is_completed = True
    reminder.completed_date = datetime.utcnow()

    await db.flush()
    await db.refresh(reminder)
    return reminder
