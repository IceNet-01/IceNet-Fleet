"""
Parts API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from app.core.database import get_db
from app.models.part import Part, PartUsage
from app.schemas.part import (
    PartCreate, PartUpdate, PartResponse,
    PartUsageCreate, PartUsageResponse
)

router = APIRouter(prefix="/parts", tags=["parts"])


# Parts
@router.get("", response_model=List[PartResponse])
async def get_parts(
    skip: int = 0,
    limit: int = 100,
    low_stock: bool = False,
    db: AsyncSession = Depends(get_db)
):
    """Get parts inventory"""
    query = select(Part)
    if low_stock:
        query = query.where(Part.quantity_on_hand <= Part.reorder_point)
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/{part_id}", response_model=PartResponse)
async def get_part(
    part_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific part"""
    query = select(Part).where(Part.id == part_id)
    result = await db.execute(query)
    part = result.scalar_one_or_none()

    if not part:
        raise HTTPException(status_code=404, detail="Part not found")

    return part


@router.post("", response_model=PartResponse, status_code=status.HTTP_201_CREATED)
async def create_part(
    part_data: PartCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new part"""
    # Check if part number already exists
    query = select(Part).where(Part.part_number == part_data.part_number)
    result = await db.execute(query)
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(
            status_code=400,
            detail=f"Part with number {part_data.part_number} already exists"
        )

    part = Part(**part_data.model_dump())
    db.add(part)
    await db.flush()
    await db.refresh(part)
    return part


@router.patch("/{part_id}", response_model=PartResponse)
async def update_part(
    part_id: int,
    part_data: PartUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a part"""
    query = select(Part).where(Part.id == part_id)
    result = await db.execute(query)
    part = result.scalar_one_or_none()

    if not part:
        raise HTTPException(status_code=404, detail="Part not found")

    update_data = part_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(part, field, value)

    await db.flush()
    await db.refresh(part)
    return part


@router.delete("/{part_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_part(
    part_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Delete a part"""
    query = select(Part).where(Part.id == part_id)
    result = await db.execute(query)
    part = result.scalar_one_or_none()

    if not part:
        raise HTTPException(status_code=404, detail="Part not found")

    await db.delete(part)


# Part Usage
@router.get("/usage/records", response_model=List[PartUsageResponse])
async def get_part_usages(
    vehicle_id: int = None,
    part_id: int = None,
    db: AsyncSession = Depends(get_db)
):
    """Get part usage records"""
    query = select(PartUsage)
    if vehicle_id:
        query = query.where(PartUsage.vehicle_id == vehicle_id)
    if part_id:
        query = query.where(PartUsage.part_id == part_id)
    result = await db.execute(query)
    return result.scalars().all()


@router.post("/usage", response_model=PartUsageResponse, status_code=status.HTTP_201_CREATED)
async def create_part_usage(
    usage_data: PartUsageCreate,
    db: AsyncSession = Depends(get_db)
):
    """Record part usage"""
    # Update part quantity
    query = select(Part).where(Part.id == usage_data.part_id)
    result = await db.execute(query)
    part = result.scalar_one_or_none()

    if not part:
        raise HTTPException(status_code=404, detail="Part not found")

    if part.quantity_on_hand < usage_data.quantity_used:
        raise HTTPException(
            status_code=400,
            detail=f"Insufficient quantity. Available: {part.quantity_on_hand}"
        )

    part.quantity_on_hand -= usage_data.quantity_used

    usage = PartUsage(**usage_data.model_dump())
    db.add(usage)
    await db.flush()
    await db.refresh(usage)
    return usage
