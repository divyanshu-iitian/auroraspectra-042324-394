# models/document.py

from typing import Optional
from pydantic import BaseModel, Field

class Document(BaseModel):
    """
    Document class representing a document in the system.
    
    Attributes:
        id (int): Unique identifier for the document.
        title (str): Title of the document.
        content (str): Content text of the document.
        author (Optional[str]): Author of the document, if known.
        created_at (Optional[datetime.datetime]): Timestamp when the document was created.
        updated_at (Optional[datetime.datetime]): Timestamp when the document was last updated.
    """
    
    id: int
    title: str
    content: str
    author: Optional[str] = Field(None, description="Author of the document")
    created_at: Optional[datetime.datetime] = Field(None, description="Timestamp when the document was created")
    updated_at: Optional[datetime.datetime] = Field(None, description="Timestamp when the document was last updated")

    class Config:
        allow_population_by_field_name = True