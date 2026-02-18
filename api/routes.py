from fastapi import APIRouter, HTTPException
from typing import List
from models.document import Document
from core.document_ingestion import process_document

router = APIRouter()

@router.post("/documents/", response_model=Document)
def create_document(file: bytes = File(...)):
    """
    Create a new document by uploading a file.
    
    :param file: The uploaded document file
    :return: The created Document object
    """
    try:
        result = process_document(file)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/documents/", response_model=List[Document])
def get_documents():
    """
    Retrieve a list of all documents.
    
    :return: A list of Document objects
    """
    try:
        # Simulate fetching documents from the database
        documents = [
            Document(id=1, title="Document 1", content="Content of Document 1"),
            Document(id=2, title="Document 2", content="Content of Document 2")
        ]
        return documents
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/documents/{document_id}/analyze/")
def analyze_document(document_id: int):
    """
    Analyze a document.
    
    :param document_id: The ID of the document to be analyzed
    :return: The analysis results
    """
    try:
        # Simulate analyzing the document
        result = {"analysis": "Document analyzed successfully"}
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))