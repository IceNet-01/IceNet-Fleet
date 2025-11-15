"""
Reminder schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.reminder import ReminderType, ReminderPriority


class ReminderBase(BaseModel):
    """Base reminder schema"""
    vehicle_id: Optional[int] = None
    type: ReminderType
    priority: ReminderPriority = ReminderPriority.MEDIUM
    title: str = Field(..., min_length=1, max_length=200)
    message: Optional[str] = None
    due_date: datetime
    remind_before_days: int = 7
    is_active: bool = True
    is_completed: bool = False
    completed_date: Optional[datetime] = None
    send_email: bool = False
    send_notification: bool = True
    notification_sent: bool = False
    notification_sent_date: Optional[datetime] = None
    related_maintenance_id: Optional[int] = None
    related_expense_id: Optional[int] = None
    is_recurring: bool = False
    recurrence_interval_days: Optional[int] = None
    notes: Optional[str] = None


class ReminderCreate(ReminderBase):
    """Schema for creating a reminder"""
    pass


class ReminderUpdate(BaseModel):
    """Schema for updating a reminder"""
    vehicle_id: Optional[int] = None
    type: Optional[ReminderType] = None
    priority: Optional[ReminderPriority] = None
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    message: Optional[str] = None
    due_date: Optional[datetime] = None
    remind_before_days: Optional[int] = None
    is_active: Optional[bool] = None
    is_completed: Optional[bool] = None
    completed_date: Optional[datetime] = None
    send_email: Optional[bool] = None
    send_notification: Optional[bool] = None
    notification_sent: Optional[bool] = None
    notification_sent_date: Optional[datetime] = None
    related_maintenance_id: Optional[int] = None
    related_expense_id: Optional[int] = None
    is_recurring: Optional[bool] = None
    recurrence_interval_days: Optional[int] = None
    notes: Optional[str] = None


class ReminderResponse(ReminderBase):
    """Schema for reminder response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
