from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.bill import Bill
from app.models.group import Group
from app.models.user import User
from app.utils.auth import get_current_user

router = APIRouter()

@router.get("/group/{group_id}")
async def get_group_balance(group_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    group = db.query(Group).filter(Group.id == group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    
    bills = db.query(Bill).filter(Bill.group_id == group_id).all()
    
    # Calculate balances
    balances = {}
    for member in group.members:
        balances[member.id] = {"username": member.username, "balance": 0.0}
    
    for bill in bills:
        # Payer gets credit
        balances[bill.payer_id]["balance"] += bill.amount
        
        # Debtors get debit
        for user_id, amount in bill.split_data.items():
            if user_id in balances:
                balances[user_id]["balance"] -= amount
    
    return {
        "group_id": group_id,
        "balances": balances
    }