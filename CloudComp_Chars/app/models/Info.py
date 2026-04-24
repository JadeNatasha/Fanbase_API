from sqlmodel import SQLModel, Field
from typing import Optional

class Info(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    section: str  
    content: str