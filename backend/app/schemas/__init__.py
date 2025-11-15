"""
Pydantic schemas for API validation
"""
from app.schemas.vehicle import (
    VehicleCreate,
    VehicleUpdate,
    VehicleResponse,
    VehicleList
)
from app.schemas.maintenance import (
    MaintenanceRecordCreate,
    MaintenanceRecordUpdate,
    MaintenanceRecordResponse,
    MaintenanceScheduleCreate,
    MaintenanceScheduleUpdate,
    MaintenanceScheduleResponse
)
from app.schemas.part import (
    PartCreate,
    PartUpdate,
    PartResponse,
    PartUsageCreate,
    PartUsageResponse
)
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse
)
from app.schemas.document import (
    DocumentCreate,
    DocumentUpdate,
    DocumentResponse
)
from app.schemas.reminder import (
    ReminderCreate,
    ReminderUpdate,
    ReminderResponse
)

__all__ = [
    "VehicleCreate",
    "VehicleUpdate",
    "VehicleResponse",
    "VehicleList",
    "MaintenanceRecordCreate",
    "MaintenanceRecordUpdate",
    "MaintenanceRecordResponse",
    "MaintenanceScheduleCreate",
    "MaintenanceScheduleUpdate",
    "MaintenanceScheduleResponse",
    "PartCreate",
    "PartUpdate",
    "PartResponse",
    "PartUsageCreate",
    "PartUsageResponse",
    "ExpenseCreate",
    "ExpenseUpdate",
    "ExpenseResponse",
    "DocumentCreate",
    "DocumentUpdate",
    "DocumentResponse",
    "ReminderCreate",
    "ReminderUpdate",
    "ReminderResponse",
]
