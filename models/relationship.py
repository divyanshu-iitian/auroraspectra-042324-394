from pydantic import BaseModel, Field, ConfigDict

class Relationship(BaseModel):
    """
    Represents a relationship between two entities in the knowledge graph.

    Attributes:
        source_entity_id (int): ID of the source entity.
        target_entity_id (int): ID of the target entity.
        relationship_type (str): Type of the relationship.
        details (dict, optional): Additional details about the relationship.
    """
    model_config = ConfigDict(from_attributes=True)

    id: int | None = Field(None, primary_key=True)
    source_entity_id: int
    target_entity_id: int
    relationship_type: str
    details: dict = Field(default_factory=dict)