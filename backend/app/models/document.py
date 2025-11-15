"""
Document storage model
"""
from sqlalchemy import Column, Integer, String, DateTime, Enum, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.core.database import Base


class DocumentType(str, enum.Enum):
    """Document type enumeration"""
    REGISTRATION = "registration"
    INSURANCE = "insurance"
    TITLE = "title"
    MANUAL = "manual"
    WARRANTY = "warranty"
    RECEIPT = "receipt"
    INVOICE = "invoice"
    INSPECTION = "inspection"
    PHOTO = "photo"
    SERVICE_RECORD = "service_record"
    MODIFICATION = "modification"
    OTHER = "other"


class Document(Base):
    """Document storage model"""
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)

    # Document Details
    type = Column(Enum(DocumentType), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text)

    # File Information
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)  # Path to stored file
    file_size = Column(Integer)  # Size in bytes
    file_type = Column(String(50))  # MIME type
    file_extension = Column(String(10))  # e.g., "pdf", "jpg", "png"

    # Document Metadata
    document_date = Column(DateTime)  # Date on the document
    expiry_date = Column(DateTime)  # For insurance, registration, etc.
    document_number = Column(String(100))  # Policy number, registration number, etc.

    # Organization
    tags = Column(Text)  # Comma-separated tags for organization
    category = Column(String(50))

    # Additional Info
    notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    vehicle = relationship("Vehicle", back_populates="documents")

    @property
    def is_expired(self):
        """Check if document is expired"""
        if self.expiry_date:
            return datetime.utcnow() > self.expiry_date
        return False

    def __repr__(self):
        return f"<Document {self.type} - {self.title}>"
