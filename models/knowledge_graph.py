# models/knowledge_graph.py
from pydantic import BaseModel, ConfigDict, Field, UUID4, List

class EntityRef(BaseModel):
    id: UUID4
    type: str
    
    model_config = {
        "orm_mode": True,
        "allow_population_by_field_name": True,
    }

class RelationshipRef(BaseModel):
    id: UUID4
    source_entity_id: UUID4
    target_entity_id: UUID4
    type: str
    
    model_config = {
        "orm_mode": True,
        "allow_population_by_field_name": True,
    }

class KnowledgeGraph(BaseModel):
    entities: List[EntityRef] = Field(default_factory=list)
    relationships: List[RelationshipRef] = Field(default_factory=list)

    model_config = {
        "orm_mode": True,
        "allow_population_by_field_name": True,
    }