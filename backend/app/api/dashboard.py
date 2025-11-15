"""
Dashboard API endpoints - Analytics and overview
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta
from app.core.database import get_db
from app.models.vehicle import Vehicle, VehicleStatus
from app.models.expense import Expense
from app.models.maintenance import MaintenanceRecord, MaintenanceSchedule
from app.models.part import Part
from app.models.reminder import Reminder

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/overview")
async def get_dashboard_overview(db: AsyncSession = Depends(get_db)):
    """Get dashboard overview with key metrics"""

    # Count vehicles by status
    vehicles_query = select(
        Vehicle.status,
        func.count(Vehicle.id).label("count")
    ).group_by(Vehicle.status)
    vehicles_result = await db.execute(vehicles_query)
    vehicle_stats = {row.status: row.count for row in vehicles_result}

    # Total vehicles
    total_vehicles = sum(vehicle_stats.values())

    # Recent expenses (last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    expenses_query = select(func.sum(Expense.amount)).where(
        Expense.expense_date >= thirty_days_ago
    )
    expenses_result = await db.execute(expenses_query)
    total_expenses_30d = expenses_result.scalar() or 0.0

    # Upcoming maintenance (next 30 days)
    thirty_days_future = datetime.utcnow() + timedelta(days=30)
    upcoming_maintenance_query = select(func.count(MaintenanceRecord.id)).where(
        MaintenanceRecord.scheduled_date <= thirty_days_future,
        MaintenanceRecord.scheduled_date >= datetime.utcnow(),
        MaintenanceRecord.status == "scheduled"
    )
    upcoming_result = await db.execute(upcoming_maintenance_query)
    upcoming_maintenance = upcoming_result.scalar() or 0

    # Overdue maintenance
    overdue_maintenance_query = select(func.count(MaintenanceRecord.id)).where(
        MaintenanceRecord.scheduled_date < datetime.utcnow(),
        MaintenanceRecord.status == "scheduled"
    )
    overdue_result = await db.execute(overdue_maintenance_query)
    overdue_maintenance = overdue_result.scalar() or 0

    # Parts low stock
    low_stock_query = select(func.count(Part.id)).where(
        Part.quantity_on_hand <= Part.reorder_point,
        Part.is_active == True
    )
    low_stock_result = await db.execute(low_stock_query)
    low_stock_parts = low_stock_result.scalar() or 0

    # Active reminders
    active_reminders_query = select(func.count(Reminder.id)).where(
        Reminder.is_active == True,
        Reminder.is_completed == False
    )
    reminders_result = await db.execute(active_reminders_query)
    active_reminders = reminders_result.scalar() or 0

    # Overdue reminders
    overdue_reminders_query = select(func.count(Reminder.id)).where(
        Reminder.due_date < datetime.utcnow(),
        Reminder.is_completed == False,
        Reminder.is_active == True
    )
    overdue_reminders_result = await db.execute(overdue_reminders_query)
    overdue_reminders = overdue_reminders_result.scalar() or 0

    return {
        "fleet": {
            "total_vehicles": total_vehicles,
            "active": vehicle_stats.get(VehicleStatus.ACTIVE, 0),
            "in_maintenance": vehicle_stats.get(VehicleStatus.MAINTENANCE, 0),
            "storage": vehicle_stats.get(VehicleStatus.STORAGE, 0),
            "retired": vehicle_stats.get(VehicleStatus.RETIRED, 0),
        },
        "expenses": {
            "last_30_days": float(total_expenses_30d),
            "average_per_vehicle": float(total_expenses_30d / total_vehicles) if total_vehicles > 0 else 0.0,
        },
        "maintenance": {
            "upcoming": upcoming_maintenance,
            "overdue": overdue_maintenance,
        },
        "inventory": {
            "low_stock_parts": low_stock_parts,
        },
        "reminders": {
            "active": active_reminders,
            "overdue": overdue_reminders,
        }
    }


@router.get("/recent-activity")
async def get_recent_activity(
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    """Get recent activity across the system"""

    # Recent maintenance
    maintenance_query = select(MaintenanceRecord).order_by(
        MaintenanceRecord.created_at.desc()
    ).limit(limit)
    maintenance_result = await db.execute(maintenance_query)
    recent_maintenance = maintenance_result.scalars().all()

    # Recent expenses
    expenses_query = select(Expense).order_by(
        Expense.expense_date.desc()
    ).limit(limit)
    expenses_result = await db.execute(expenses_query)
    recent_expenses = expenses_result.scalars().all()

    return {
        "recent_maintenance": [
            {
                "id": m.id,
                "vehicle_id": m.vehicle_id,
                "type": m.type,
                "title": m.title,
                "status": m.status,
                "date": m.scheduled_date or m.completed_date,
            }
            for m in recent_maintenance
        ],
        "recent_expenses": [
            {
                "id": e.id,
                "vehicle_id": e.vehicle_id,
                "category": e.category,
                "title": e.title,
                "amount": float(e.amount),
                "date": e.expense_date,
            }
            for e in recent_expenses
        ],
    }
