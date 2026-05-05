from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# Base schema for Task
class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, example="Buy groceries")
    description: Optional[str] = Field(None, max_length=500, example="Milk, eggs, and bread")

# Schema for creating a Task
class TaskCreate(TaskBase):
    pass

# Schema for updating a Task
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    completed: Optional[bool] = None

# Schema for returning a Task (including DB-generated fields)
class TaskResponse(TaskBase):
    id: int
    completed: bool
    created_at: datetime

    class Config:
        from_attributes = True # Allows Pydantic to read SQLAlchemy models
