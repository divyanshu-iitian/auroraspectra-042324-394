from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class Entity(BaseModel):
    id: str = Field(..., description="Unique identifier for the entity")
    label: str = Field(..., description="Label or name of the entity")
    type: Optional[str] = Field(None, description="Type or category of the entity")
    description: Optional[str] = Field(None, description="Detailed description of the entity")
    
    model_config = ConfigDict(orm_mode=True)