"""
Expense tracking model
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class ExpenseCategory(str, enum.Enum):
    """Expense category enumeration"""
    FUEL = "fuel"
    MAINTENANCE = "maintenance"
    REPAIR = "repair"
    PARTS = "parts"
    INSURANCE = "insurance"
    REGISTRATION = "registration"
    TAXES = "taxes"
    TOLLS = "tolls"
    PARKING = "parking"
    TIRES = "tires"
    UPGRADE = "upgrade"
    MODIFICATION = "modification"
    CLEANING = "cleaning"
    STORAGE = "storage"
    LOAN_PAYMENT = "loan_payment"
    LEASE_PAYMENT = "lease_payment"
    DEPRECIATION = "depreciation"
    OTHER = "other"


class PaymentMethod(str, enum.Enum):
    """Payment method enumeration"""
    CASH = "cash"
    CREDIT_CARD = "credit_card"
    DEBIT_CARD = "debit_card"
    CHECK = "check"
    BANK_TRANSFER = "bank_transfer"
    OTHER = "other"


class Expense(Base):
    """Expense tracking model"""
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)

    # Expense Details
    category = Column(Enum(ExpenseCategory), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)

    # Financial Details
    amount = Column(Float, nullable=False)
    payment_method = Column(Enum(PaymentMethod))
    currency = Column(String(3), default="USD")

    # When & Where
    expense_date = Column(DateTime, nullable=False, default=datetime.utcnow)
    vendor = Column(String(100))
    location = Column(String(200))

    # Metrics at time of expense
    odometer_reading = Column(Float)
    engine_hours = Column(Float)

    # Fuel-specific fields
    fuel_quantity = Column(Float)  # Gallons or Liters
    fuel_unit = Column(String(10))  # "gallons" or "liters"
    fuel_price_per_unit = Column(Float)  # Price per gallon/liter

    # Tax & Accounting
    is_tax_deductible = Column(String(10), default="no")  # "yes" or "no"
    tax_amount = Column(Float)
    invoice_number = Column(String(50))

    # Documentation
    receipt_url = Column(String(255))
    invoice_url = Column(String(255))

    # Warranty
    warranty_months = Column(Integer)
    warranty_expires = Column(DateTime)

    # Additional Info
    notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="expenses")

    @property
    def fuel_efficiency(self):
        """Calculate fuel efficiency if this is a fuel expense"""
        if self.category == ExpenseCategory.FUEL and self.fuel_quantity:
            # This would need previous odometer reading to calculate MPG/KPL
            # Could be calculated at application level
            return None
        return None

    def __repr__(self):
        return f"<Expense {self.category} - ${self.amount} on {self.expense_date}>"
