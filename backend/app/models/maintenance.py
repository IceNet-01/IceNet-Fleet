"""
Maintenance models
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class MaintenanceType(str, enum.Enum):
    """Maintenance type enumeration"""
    OIL_CHANGE = "oil_change"
    TIRE_ROTATION = "tire_rotation"
    BRAKE_SERVICE = "brake_service"
    TRANSMISSION = "transmission"
    COOLANT = "coolant"
    AIR_FILTER = "air_filter"
    FUEL_FILTER = "fuel_filter"
    SPARK_PLUGS = "spark_plugs"
    BATTERY = "battery"
    INSPECTION = "inspection"
    TUNE_UP = "tune_up"
    TIRE_REPLACEMENT = "tire_replacement"
    ALIGNMENT = "alignment"
    SUSPENSION = "suspension"
    EXHAUST = "exhaust"
    BELTS_HOSES = "belts_hoses"
    FLUIDS = "fluids"
    REPAIR = "repair"
    MODIFICATION = "modification"
    OTHER = "other"


class MaintenanceStatus(str, enum.Enum):
    """Maintenance status enumeration"""
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class IntervalType(str, enum.Enum):
    """Interval type for scheduled maintenance"""
    MILES = "miles"
    KILOMETERS = "kilometers"
    HOURS = "hours"
    DAYS = "days"
    MONTHS = "months"


class MaintenanceRecord(Base):
    """Maintenance record model - tracks completed/scheduled maintenance"""
    __tablename__ = "maintenance_records"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)

    # Maintenance Details
    type = Column(Enum(MaintenanceType), nullable=False)
    status = Column(Enum(MaintenanceStatus), nullable=False, default=MaintenanceStatus.SCHEDULED)
    title = Column(String(200), nullable=False)
    description = Column(Text)

    # When
    scheduled_date = Column(DateTime)
    completed_date = Column(DateTime)

    # Metrics at time of service
    odometer_reading = Column(Float)
    engine_hours = Column(Float)

    # Service Provider
    service_provider = Column(String(100))
    technician = Column(String(100))
    labor_hours = Column(Float)
    labor_cost = Column(Float)

    # Costs
    parts_cost = Column(Float, default=0.0)
    total_cost = Column(Float, default=0.0)

    # Additional Info
    warranty_until = Column(DateTime)  # Warranty expiration
    notes = Column(Text)
    receipt_url = Column(String(255))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="maintenance_records")

    def __repr__(self):
        return f"<MaintenanceRecord {self.title} - {self.status}>"


class MaintenanceSchedule(Base):
    """Maintenance schedule model - recurring maintenance tasks"""
    __tablename__ = "maintenance_schedules"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)

    # Schedule Details
    type = Column(Enum(MaintenanceType), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)

    # Interval Configuration
    interval_type = Column(Enum(IntervalType), nullable=False)
    interval_value = Column(Integer, nullable=False)  # e.g., 3000 miles, 6 months

    # Last Service
    last_service_date = Column(DateTime)
    last_service_odometer = Column(Float)
    last_service_hours = Column(Float)

    # Next Service (calculated)
    next_service_date = Column(DateTime)
    next_service_odometer = Column(Float)
    next_service_hours = Column(Float)

    # Alert settings
    alert_threshold = Column(Integer, default=10)  # Alert when within 10% of due
    is_active = Column(Boolean, default=True)

    # Cost estimates
    estimated_cost = Column(Float)

    # Additional Info
    notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="maintenance_schedules")

    def __repr__(self):
        return f"<MaintenanceSchedule {self.title} every {self.interval_value} {self.interval_type}>"
