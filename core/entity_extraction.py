from typing import Optional
from pydantic import BaseModel, ConfigDict

class Entity(BaseModel):
    model_config = ConfigDict(orm_mode=True)
    
    id: Optional[int] = None
    name: str
    type: str
    description: Optional[str] = None