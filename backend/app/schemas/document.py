"""
Document schemas for API validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.document import DocumentType


class DocumentBase(BaseModel):
    """Base document schema"""
    vehicle_id: int
    type: DocumentType
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    file_name: str
    file_path: str
    file_size: Optional[int] = None
    file_type: Optional[str] = None
    file_extension: Optional[str] = None
    document_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None
    document_number: Optional[str] = None
    tags: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None


class DocumentCreate(DocumentBase):
    """Schema for creating a document"""
    pass


class DocumentUpdate(BaseModel):
    """Schema for updating a document"""
    type: Optional[DocumentType] = None
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    file_name: Optional[str] = None
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    file_type: Optional[str] = None
    file_extension: Optional[str] = None
    document_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None
    document_number: Optional[str] = None
    tags: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None


class DocumentResponse(DocumentBase):
    """Schema for document response"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
