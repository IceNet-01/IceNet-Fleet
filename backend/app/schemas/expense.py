"""
Expense schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.expense import ExpenseCategory, PaymentMethod


class ExpenseBase(BaseModel):
    """Base expense schema"""
    vehicle_id: int
    category: ExpenseCategory
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    amount: float = Field(..., gt=0)
    payment_method: Optional[PaymentMethod] = None
    currency: str = "USD"
    expense_date: datetime
    vendor: Optional[str] = None
    location: Optional[str] = None
    odometer_reading: Optional[float] = None
    engine_hours: Optional[float] = None
    fuel_quantity: Optional[float] = None
    fuel_unit: Optional[str] = None
    fuel_price_per_unit: Optional[float] = None
    is_tax_deductible: str = "no"
    tax_amount: Optional[float] = None
    invoice_number: Optional[str] = None
    receipt_url: Optional[str] = None
    invoice_url: Optional[str] = None
    warranty_months: Optional[int] = None
    warranty_expires: Optional[datetime] = None
    notes: Optional[str] = None


class ExpenseCreate(ExpenseBase):
    """Schema for creating an expense"""
    pass


class ExpenseUpdate(BaseModel):
    """Schema for updating an expense"""
    category: Optional[ExpenseCategory] = None
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    amount: Optional[float] = Field(None, gt=0)
    payment_method: Optional[PaymentMethod] = None
    currency: Optional[str] = None
    expense_date: Optional[datetime] = None
    vendor: Optional[str] = None
    location: Optional[str] = None
    odometer_reading: Optional[float] = None
    engine_hours: Optional[float] = None
    fuel_quantity: Optional[float] = None
    fuel_unit: Optional[str] = None
    fuel_price_per_unit: Optional[float] = None
    is_tax_deductible: Optional[str] = None
    tax_amount: Optional[float] = None
    invoice_number: Optional[str] = None
    receipt_url: Optional[str] = None
    invoice_url: Optional[str] = None
    warranty_months: Optional[int] = None
    warranty_expires: Optional[datetime] = None
    notes: Optional[str] = None


class ExpenseResponse(ExpenseBase):
    """Schema for expense response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
