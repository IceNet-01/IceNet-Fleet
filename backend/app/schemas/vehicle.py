"""
Vehicle schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from app.models.vehicle import VehicleType, VehicleStatus, FuelType


class VehicleBase(BaseModel):
    """Base vehicle schema"""
    name: str = Field(..., min_length=1, max_length=100)
    type: VehicleType
    status: VehicleStatus = VehicleStatus.ACTIVE
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = Field(None, ge=1900, le=2100)
    vin: Optional[str] = Field(None, max_length=17)
    license_plate: Optional[str] = None
    color: Optional[str] = None
    fuel_type: Optional[FuelType] = None
    engine_size: Optional[str] = None
    transmission: Optional[str] = None
    current_odometer: float = 0.0
    current_engine_hours: float = 0.0
    odometer_unit: str = "miles"
    purchase_date: Optional[datetime] = None
    purchase_price: Optional[float] = None
    purchase_odometer: Optional[float] = None
    insurance_company: Optional[str] = None
    insurance_policy: Optional[str] = None
    insurance_expiry: Optional[datetime] = None
    registration_expiry: Optional[datetime] = None
    weight: Optional[float] = None
    capacity: Optional[float] = None
    tire_size: Optional[str] = None
    notes: Optional[str] = None
    photo_url: Optional[str] = None


class VehicleCreate(VehicleBase):
    """Schema for creating a vehicle"""
    pass


class VehicleUpdate(BaseModel):
    """Schema for updating a vehicle"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    type: Optional[VehicleType] = None
    status: Optional[VehicleStatus] = None
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = Field(None, ge=1900, le=2100)
    vin: Optional[str] = Field(None, max_length=17)
    license_plate: Optional[str] = None
    color: Optional[str] = None
    fuel_type: Optional[FuelType] = None
    engine_size: Optional[str] = None
    transmission: Optional[str] = None
    current_odometer: Optional[float] = None
    current_engine_hours: Optional[float] = None
    odometer_unit: Optional[str] = None
    purchase_date: Optional[datetime] = None
    purchase_price: Optional[float] = None
    purchase_odometer: Optional[float] = None
    insurance_company: Optional[str] = None
    insurance_policy: Optional[str] = None
    insurance_expiry: Optional[datetime] = None
    registration_expiry: Optional[datetime] = None
    weight: Optional[float] = None
    capacity: Optional[float] = None
    tire_size: Optional[str] = None
    notes: Optional[str] = None
    photo_url: Optional[str] = None


class VehicleResponse(VehicleBase):
    """Schema for vehicle response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class VehicleList(BaseModel):
    """Schema for list of vehicles"""
    total: int
    vehicles: List[VehicleResponse]
