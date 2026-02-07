from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.bill import Bill
from app.models.group import Group
from app.models.user import User
from app.utils.auth import get_current_user
from pydantic import BaseModel
from typing import Dict, List

router = APIRouter()

class BillCreate(BaseModel):
    group_id: int
    description: str
    amount: float
    split_data: Dict[int, float]  # {user_id: amount}
    sarcastic_comment: str = None

class BillResponse(BaseModel):
    id: int
    group_id: int
    payer_id: int
    description: str
    amount: float
    split_data: Dict
    sarcastic_comment: str
    
    class Config:
        from_attributes = True

@router.post("/", response_model=BillResponse)
async def create_bill(bill: BillCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    group = db.query(Group).filter(Group.id == bill.group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    
    new_bill = Bill(
        group_id=bill.group_id,
        payer_id=current_user.id,
        description=bill.description,
        amount=bill.amount,
        split_data=bill.split_data,
        sarcastic_comment=bill.sarcastic_comment
    )
    db.add(new_bill)
    db.commit()
    db.refresh(new_bill)
    return new_bill

@router.get("/group/{group_id}", response_model=List[BillResponse])
async def get_group_bills(group_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    bills = db.query(Bill).filter(Bill.group_id == group_id).all()
    return bills