"""
Reminder/Alert model
"""
from sqlalchemy import Column, Integer, String, DateTime, Enum, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class ReminderType(str, enum.Enum):
    """Reminder type enumeration"""
    MAINTENANCE_DUE = "maintenance_due"
    INSURANCE_EXPIRY = "insurance_expiry"
    REGISTRATION_EXPIRY = "registration_expiry"
    INSPECTION_DUE = "inspection_due"
    WARRANTY_EXPIRY = "warranty_expiry"
    PART_REORDER = "part_reorder"
    DOCUMENT_EXPIRY = "document_expiry"
    CUSTOM = "custom"


class ReminderPriority(str, enum.Enum):
    """Reminder priority enumeration"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Reminder(Base):
    """Reminder/Alert model"""
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=True)  # Null for fleet-wide reminders

    # Reminder Details
    type = Column(Enum(ReminderType), nullable=False)
    priority = Column(Enum(ReminderPriority), nullable=False, default=ReminderPriority.MEDIUM)
    title = Column(String(200), nullable=False)
    message = Column(Text)

    # When
    due_date = Column(DateTime, nullable=False)
    remind_before_days = Column(Integer, default=7)  # Send reminder X days before due

    # Status
    is_active = Column(Boolean, default=True)
    is_completed = Column(Boolean, default=False)
    completed_date = Column(DateTime)

    # Notification Settings
    send_email = Column(Boolean, default=False)
    send_notification = Column(Boolean, default=True)
    notification_sent = Column(Boolean, default=False)
    notification_sent_date = Column(DateTime)

    # Related Records (for reference)
    related_maintenance_id = Column(Integer, ForeignKey("maintenance_schedules.id"), nullable=True)
    related_expense_id = Column(Integer, ForeignKey("expenses.id"), nullable=True)

    # Recurring
    is_recurring = Column(Boolean, default=False)
    recurrence_interval_days = Column(Integer)

    # Additional Info
    notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="reminders")

    @property
    def is_overdue(self):
        """Check if reminder is overdue"""
        return datetime.utcnow() > self.due_date and not self.is_completed

    @property
    def days_until_due(self):
        """Calculate days until due"""
        if self.due_date:
            delta = self.due_date - datetime.utcnow()
            return delta.days
        return None

    def __repr__(self):
        return f"<Reminder {self.type} - {self.title} due {self.due_date}>"
