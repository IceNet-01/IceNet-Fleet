"""
Vehicle model
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class VehicleType(str, enum.Enum):
    """Vehicle type enumeration"""
    CAR = "car"
    TRUCK = "truck"
    TRACTOR = "tractor"
    TRAILER = "trailer"
    MOTORCYCLE = "motorcycle"
    ATV = "atv"
    UTV = "utv"
    EQUIPMENT = "equipment"
    OTHER = "other"


class VehicleStatus(str, enum.Enum):
    """Vehicle status enumeration"""
    ACTIVE = "active"
    MAINTENANCE = "maintenance"
    STORAGE = "storage"
    RETIRED = "retired"
    SOLD = "sold"


class FuelType(str, enum.Enum):
    """Fuel type enumeration"""
    GASOLINE = "gasoline"
    DIESEL = "diesel"
    ELECTRIC = "electric"
    HYBRID = "hybrid"
    PROPANE = "propane"
    NATURAL_GAS = "natural_gas"
    OTHER = "other"


class Vehicle(Base):
    """Vehicle model"""
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)

    # Basic Information
    name = Column(String(100), nullable=False)  # User-friendly name
    type = Column(Enum(VehicleType), nullable=False, default=VehicleType.CAR)
    status = Column(Enum(VehicleStatus), nullable=False, default=VehicleStatus.ACTIVE)

    # Vehicle Details
    make = Column(String(50))
    model = Column(String(50))
    year = Column(Integer)
    vin = Column(String(17), unique=True, index=True)
    license_plate = Column(String(20))
    color = Column(String(30))

    # Engine & Fuel
    fuel_type = Column(Enum(FuelType))
    engine_size = Column(String(20))  # e.g., "5.7L V8"
    transmission = Column(String(30))  # e.g., "Automatic", "Manual 6-speed"

    # Current Metrics
    current_odometer = Column(Float, default=0.0)  # Miles or Kilometers
    current_engine_hours = Column(Float, default=0.0)  # For equipment
    odometer_unit = Column(String(10), default="miles")  # miles or kilometers

    # Purchase Information
    purchase_date = Column(DateTime)
    purchase_price = Column(Float)
    purchase_odometer = Column(Float)

    # Insurance & Registration
    insurance_company = Column(String(100))
    insurance_policy = Column(String(50))
    insurance_expiry = Column(DateTime)
    registration_expiry = Column(DateTime)

    # Physical Details
    weight = Column(Float)  # Vehicle weight
    capacity = Column(Float)  # Cargo/towing capacity
    tire_size = Column(String(30))

    # Additional Information
    notes = Column(Text)
    photo_url = Column(String(255))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    maintenance_records = relationship("MaintenanceRecord", back_populates="vehicle", cascade="all, delete-orphan")
    maintenance_schedules = relationship("MaintenanceSchedule", back_populates="vehicle", cascade="all, delete-orphan")
    expenses = relationship("Expense", back_populates="vehicle", cascade="all, delete-orphan")
    documents = relationship("Document", back_populates="vehicle", cascade="all, delete-orphan")
    reminders = relationship("Reminder", back_populates="vehicle", cascade="all, delete-orphan")
    part_usages = relationship("PartUsage", back_populates="vehicle", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Vehicle {self.name} ({self.make} {self.model})>"
