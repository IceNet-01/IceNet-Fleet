"""
Parts inventory models
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Part(Base):
    """Parts inventory model"""
    __tablename__ = "parts"

    id = Column(Integer, primary_key=True, index=True)

    # Part Information
    part_number = Column(String(50), unique=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    category = Column(String(50))  # e.g., "Engine", "Brakes", "Electrical"

    # Inventory
    quantity_on_hand = Column(Integer, default=0)
    quantity_reserved = Column(Integer, default=0)  # Reserved for scheduled maintenance
    reorder_point = Column(Integer, default=0)  # Alert when quantity falls below this
    reorder_quantity = Column(Integer, default=1)  # How many to order
    location = Column(String(100))  # Storage location

    # Pricing
    unit_cost = Column(Float, default=0.0)
    unit_price = Column(Float, default=0.0)  # If selling parts

    # Supplier Information
    supplier_name = Column(String(100))
    supplier_part_number = Column(String(50))
    supplier_phone = Column(String(20))
    supplier_email = Column(String(100))
    supplier_website = Column(String(255))

    # Specifications
    brand = Column(String(50))
    oem_number = Column(String(50))  # Original Equipment Manufacturer number
    weight = Column(Float)
    dimensions = Column(String(50))  # e.g., "10x5x3 inches"

    # Compatibility (optional - could link to specific vehicles)
    compatible_makes = Column(Text)  # JSON array or comma-separated
    compatible_models = Column(Text)

    # Status
    is_active = Column(Boolean, default=True)
    is_critical = Column(Boolean, default=False)  # Critical parts to keep in stock

    # Additional Info
    notes = Column(Text)
    photo_url = Column(String(255))
    datasheet_url = Column(String(255))

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    usages = relationship("PartUsage", back_populates="part", cascade="all, delete-orphan")

    @property
    def quantity_available(self):
        """Calculate available quantity (on hand - reserved)"""
        return self.quantity_on_hand - self.quantity_reserved

    @property
    def needs_reorder(self):
        """Check if part needs to be reordered"""
        return self.quantity_on_hand <= self.reorder_point

    def __repr__(self):
        return f"<Part {self.part_number} - {self.name}>"


class PartUsage(Base):
    """Part usage tracking - links parts to maintenance and vehicles"""
    __tablename__ = "part_usages"

    id = Column(Integer, primary_key=True, index=True)

    # Links
    part_id = Column(Integer, ForeignKey("parts.id"), nullable=False)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    maintenance_record_id = Column(Integer, ForeignKey("maintenance_records.id"), nullable=True)

    # Usage Details
    quantity_used = Column(Integer, nullable=False, default=1)
    unit_cost_at_time = Column(Float)  # Cost at time of use (for historical tracking)
    total_cost = Column(Float)  # quantity * unit_cost

    # When
    used_date = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Metrics at time of installation
    odometer_reading = Column(Float)
    engine_hours = Column(Float)

    # Additional Info
    notes = Column(Text)
    installed_by = Column(String(100))  # Who installed it

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    part = relationship("Part", back_populates="usages")
    vehicle = relationship("Vehicle", back_populates="part_usages")
    maintenance_record = relationship("MaintenanceRecord")

    def __repr__(self):
        return f"<PartUsage {self.quantity_used}x Part#{self.part_id} on Vehicle#{self.vehicle_id}>"
