from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):  
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    talent: str
    description: str
    voice_actor: Optional[str] = None