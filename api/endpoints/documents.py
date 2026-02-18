from pydantic import BaseModel, ConfigDict

class Entity(BaseModel):
    model_config = ConfigDict(orm_mode=True)  # Use ConfigDict instead of orm_mode

    id: int
    name: str
    description: str