from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from models.relationship import Relationship as DBRelationship
from core.relationship_modeling import create_relationship, update_relationship, delete_relationship
from utils.db import get_db

router = APIRouter()

class RelationshipRequest(BaseModel):
    entity_id1: int = Field(..., description="ID of the first entity")
    entity_id2: int = Field(..., description="ID of the second entity")
    relationship_type: str = Field(..., description="Type of the relationship")

@router.post("/relationships/", response_model=RelationshipRequest)
async def create_new_relationship(relationship_request: RelationshipRequest, db: Session = Depends(get_db)):
    """
    Create a new relationship between two entities.
    
    Args:
        relationship_request (RelationshipRequest): Data for creating the relationship
    
    Returns:
        RelationshipRequest: Created relationship data
    """
    try:
        created_relationship = create_relationship(db=db, relationship=relationship_request)
        return created_relationship
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not create relationship: {str(e)}")

@router.put("/relationships/{relationship_id}", response_model=RelationshipRequest)
async def update_existing_relationship(relationship_id: int, relationship_request: RelationshipRequest, db: Session = Depends(get_db)):
    """
    Update an existing relationship.
    
    Args:
        relationship_id (int): ID of the relationship to update
        relationship_request (RelationshipRequest): Updated data for the relationship
    
    Returns:
        RelationshipRequest: Updated relationship data
    """
    try:
        updated_relationship = update_relationship(db=db, relationship_id=relationship_id, relationship=relationship_request)
        return updated_relationship
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not update relationship: {str(e)}")

@router.delete("/relationships/{relationship_id}", status_code=204)
async def delete_existing_relationship(relationship_id: int, db: Session = Depends(get_db)):
    """
    Delete an existing relationship.
    
    Args:
        relationship_id (int): ID of the relationship to delete
    """
    try:
        delete_relationship(db=db, relationship_id=relationship_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not delete relationship: {str(e)}")

@router.get("/relationships/", response_model=list[DBRelationship])
async def get_all_relationships(db: Session = Depends(get_db)):
    """
    Get all relationships.
    
    Returns:
        list[DBRelationship]: List of all relationships
    """
    try:
        relationships = db.query(DBRelationship).all()
        return relationships
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not retrieve relationships: {str(e)}")

@router.get("/relationships/{relationship_id}", response_model=DBRelationship)
async def get_relationship(relationship_id: int, db: Session = Depends(get_db)):
    """
    Get a specific relationship by ID.
    
    Args:
        relationship_id (int): ID of the relationship to retrieve
    
    Returns:
        DBRelationship: Relationship data
    """
    try:
        relationship = db.query(DBRelationship).filter(DBRelationship.id == relationship_id).first()
        if not relationship:
            raise HTTPException(status_code=404, detail="Relationship not found")
        return relationship
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not retrieve relationship: {str(e)}")