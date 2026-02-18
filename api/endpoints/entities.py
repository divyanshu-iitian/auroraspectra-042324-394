from fastapi import APIRouter, HTTPException, Depends

router = APIRouter()

@router.get("/entities", response_description="List all entities")
async def get_entities():
    """
    Retrieves a list of all entities.
    """
    try:
        # Logic to fetch entities from the database or service
        entities = await EntityService.list_all()
        return {"entities": entities}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/entity", response_description="Create a new entity")
async def create_entity(entity: EntitySchema, auth_user: User = Depends(get_current_user)):
    """
    Creates a new entity.
    """
    try:
        # Logic to create a new entity
        created_entity = await EntityService.create(entity)
        return {"entity": created_entity}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/entity/{id}", response_description="Update an existing entity")
async def update_entity(id: str, entity: EntitySchema, auth_user: User = Depends(get_current_user)):
    """
    Updates an existing entity.
    """
    try:
        # Logic to update an existing entity
        updated_entity = await EntityService.update(id, entity)
        return {"entity": updated_entity}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/entity/{id}", response_description="Delete an entity")
async def delete_entity(id: str, auth_user: User = Depends(get_current_user)):
    """
    Deletes an existing entity.
    """
    try:
        # Logic to delete an entity
        await EntityService.delete(id)
        return {"message": "Entity deleted"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))