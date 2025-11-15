"""
Vehicle API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List
from app.core.database import get_db
from app.models.vehicle import Vehicle
from app.schemas.vehicle import VehicleCreate, VehicleUpdate, VehicleResponse, VehicleList

router = APIRouter(prefix="/vehicles", tags=["vehicles"])


@router.get("", response_model=VehicleList)
async def get_vehicles(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get all vehicles"""
    # Get total count
    count_query = select(func.count(Vehicle.id))
    total_result = await db.execute(count_query)
    total = total_result.scalar()

    # Get vehicles
    query = select(Vehicle).offset(skip).limit(limit)
    result = await db.execute(query)
    vehicles = result.scalars().all()

    return VehicleList(total=total, vehicles=vehicles)


@router.get("/{vehicle_id}", response_model=VehicleResponse)
async def get_vehicle(
    vehicle_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific vehicle"""
    query = select(Vehicle).where(Vehicle.id == vehicle_id)
    result = await db.execute(query)
    vehicle = result.scalar_one_or_none()

    if not vehicle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vehicle with id {vehicle_id} not found"
        )

    return vehicle


@router.post("", response_model=VehicleResponse, status_code=status.HTTP_201_CREATED)
async def create_vehicle(
    vehicle_data: VehicleCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new vehicle"""
    # Check if VIN already exists (if provided)
    if vehicle_data.vin:
        query = select(Vehicle).where(Vehicle.vin == vehicle_data.vin)
        result = await db.execute(query)
        existing = result.scalar_one_or_none()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Vehicle with VIN {vehicle_data.vin} already exists"
            )

    vehicle = Vehicle(**vehicle_data.model_dump())
    db.add(vehicle)
    await db.flush()
    await db.refresh(vehicle)

    return vehicle


@router.patch("/{vehicle_id}", response_model=VehicleResponse)
async def update_vehicle(
    vehicle_id: int,
    vehicle_data: VehicleUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a vehicle"""
    query = select(Vehicle).where(Vehicle.id == vehicle_id)
    result = await db.execute(query)
    vehicle = result.scalar_one_or_none()

    if not vehicle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vehicle with id {vehicle_id} not found"
        )

    # Update fields
    update_data = vehicle_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(vehicle, field, value)

    await db.flush()
    await db.refresh(vehicle)

    return vehicle


@router.delete("/{vehicle_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_vehicle(
    vehicle_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a vehicle"""
    query = select(Vehicle).where(Vehicle.id == vehicle_id)
    result = await db.execute(query)
    vehicle = result.scalar_one_or_none()

    if not vehicle:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vehicle with id {vehicle_id} not found"
        )

    await db.delete(vehicle)
    return None
