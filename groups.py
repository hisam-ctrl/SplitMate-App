from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.group import Group
from app.models.user import User
from app.utils.auth import get_current_user
from pydantic import BaseModel
from typing import List

router = APIRouter()

class GroupCreate(BaseModel):
    name: str
    description: str = None

class GroupResponse(BaseModel):
    id: int
    name: str
    description: str
    creator_id: int
    
    class Config:
        from_attributes = True

@router.post("/", response_model=GroupResponse)
async def create_group(group: GroupCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_group = Group(
        name=group.name,
        description=group.description,
        creator_id=current_user.id
    )
    new_group.members.append(current_user)
    db.add(new_group)
    db.commit()
    db.refresh(new_group)
    return new_group

@router.get("/", response_model=List[GroupResponse])
async def get_user_groups(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Group).filter(Group.members.any(User.id == current_user.id)).all()

@router.get("/{group_id}", response_model=GroupResponse)
async def get_group(group_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    group = db.query(Group).filter(Group.id == group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    return group

@router.post("/{group_id}/members/{user_id}")
async def add_member_to_group(group_id: int, user_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    group = db.query(Group).filter(Group.id == group_id).first()
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user not in group.members:
        group.members.append(user)
        db.commit()
    
    return {"message": f"{user.username} added to group"}