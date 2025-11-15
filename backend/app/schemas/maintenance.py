"""
Maintenance schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.maintenance import MaintenanceType, MaintenanceStatus, IntervalType


# Maintenance Record Schemas
class MaintenanceRecordBase(BaseModel):
    """Base maintenance record schema"""
    vehicle_id: int
    type: MaintenanceType
    status: MaintenanceStatus = MaintenanceStatus.SCHEDULED
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    odometer_reading: Optional[float] = None
    engine_hours: Optional[float] = None
    service_provider: Optional[str] = None
    technician: Optional[str] = None
    labor_hours: Optional[float] = None
    labor_cost: Optional[float] = None
    parts_cost: float = 0.0
    total_cost: float = 0.0
    warranty_until: Optional[datetime] = None
    notes: Optional[str] = None
    receipt_url: Optional[str] = None


class MaintenanceRecordCreate(MaintenanceRecordBase):
    """Schema for creating a maintenance record"""
    pass


class MaintenanceRecordUpdate(BaseModel):
    """Schema for updating a maintenance record"""
    type: Optional[MaintenanceType] = None
    status: Optional[MaintenanceStatus] = None
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    odometer_reading: Optional[float] = None
    engine_hours: Optional[float] = None
    service_provider: Optional[str] = None
    technician: Optional[str] = None
    labor_hours: Optional[float] = None
    labor_cost: Optional[float] = None
    parts_cost: Optional[float] = None
    total_cost: Optional[float] = None
    warranty_until: Optional[datetime] = None
    notes: Optional[str] = None
    receipt_url: Optional[str] = None


class MaintenanceRecordResponse(MaintenanceRecordBase):
    """Schema for maintenance record response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Maintenance Schedule Schemas
class MaintenanceScheduleBase(BaseModel):
    """Base maintenance schedule schema"""
    vehicle_id: int
    type: MaintenanceType
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    interval_type: IntervalType
    interval_value: int = Field(..., gt=0)
    last_service_date: Optional[datetime] = None
    last_service_odometer: Optional[float] = None
    last_service_hours: Optional[float] = None
    next_service_date: Optional[datetime] = None
    next_service_odometer: Optional[float] = None
    next_service_hours: Optional[float] = None
    alert_threshold: int = 10
    is_active: bool = True
    estimated_cost: Optional[float] = None
    notes: Optional[str] = None


class MaintenanceScheduleCreate(MaintenanceScheduleBase):
    """Schema for creating a maintenance schedule"""
    pass


class MaintenanceScheduleUpdate(BaseModel):
    """Schema for updating a maintenance schedule"""
    type: Optional[MaintenanceType] = None
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    interval_type: Optional[IntervalType] = None
    interval_value: Optional[int] = Field(None, gt=0)
    last_service_date: Optional[datetime] = None
    last_service_odometer: Optional[float] = None
    last_service_hours: Optional[float] = None
    next_service_date: Optional[datetime] = None
    next_service_odometer: Optional[float] = None
    next_service_hours: Optional[float] = None
    alert_threshold: Optional[int] = None
    is_active: Optional[bool] = None
    estimated_cost: Optional[float] = None
    notes: Optional[str] = None


class MaintenanceScheduleResponse(MaintenanceScheduleBase):
    """Schema for maintenance schedule response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
