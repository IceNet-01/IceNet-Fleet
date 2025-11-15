"""
Part schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# Part Schemas
class PartBase(BaseModel):
    """Base part schema"""
    part_number: str = Field(..., min_length=1, max_length=50)
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = None
    quantity_on_hand: int = 0
    quantity_reserved: int = 0
    reorder_point: int = 0
    reorder_quantity: int = 1
    location: Optional[str] = None
    unit_cost: float = 0.0
    unit_price: float = 0.0
    supplier_name: Optional[str] = None
    supplier_part_number: Optional[str] = None
    supplier_phone: Optional[str] = None
    supplier_email: Optional[str] = None
    supplier_website: Optional[str] = None
    brand: Optional[str] = None
    oem_number: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[str] = None
    compatible_makes: Optional[str] = None
    compatible_models: Optional[str] = None
    is_active: bool = True
    is_critical: bool = False
    notes: Optional[str] = None
    photo_url: Optional[str] = None
    datasheet_url: Optional[str] = None


class PartCreate(PartBase):
    """Schema for creating a part"""
    pass


class PartUpdate(BaseModel):
    """Schema for updating a part"""
    part_number: Optional[str] = Field(None, min_length=1, max_length=50)
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    category: Optional[str] = None
    quantity_on_hand: Optional[int] = None
    quantity_reserved: Optional[int] = None
    reorder_point: Optional[int] = None
    reorder_quantity: Optional[int] = None
    location: Optional[str] = None
    unit_cost: Optional[float] = None
    unit_price: Optional[float] = None
    supplier_name: Optional[str] = None
    supplier_part_number: Optional[str] = None
    supplier_phone: Optional[str] = None
    supplier_email: Optional[str] = None
    supplier_website: Optional[str] = None
    brand: Optional[str] = None
    oem_number: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[str] = None
    compatible_makes: Optional[str] = None
    compatible_models: Optional[str] = None
    is_active: Optional[bool] = None
    is_critical: Optional[bool] = None
    notes: Optional[str] = None
    photo_url: Optional[str] = None
    datasheet_url: Optional[str] = None


class PartResponse(PartBase):
    """Schema for part response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Part Usage Schemas
class PartUsageBase(BaseModel):
    """Base part usage schema"""
    part_id: int
    vehicle_id: int
    maintenance_record_id: Optional[int] = None
    quantity_used: int = Field(..., gt=0)
    unit_cost_at_time: Optional[float] = None
    total_cost: Optional[float] = None
    used_date: datetime
    odometer_reading: Optional[float] = None
    engine_hours: Optional[float] = None
    notes: Optional[str] = None
    installed_by: Optional[str] = None


class PartUsageCreate(PartUsageBase):
    """Schema for creating a part usage record"""
    pass


class PartUsageResponse(PartUsageBase):
    """Schema for part usage response"""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
