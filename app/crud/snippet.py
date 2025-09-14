from sqlalchemy.orm import Session
from app.schemas.snippet import SnippetCreate
from app.db import  models

def create_snippet(db: Session, snippet: SnippetCreate):
    db_snippet = models.Snippet(snippet.model_dump())
    db.add(db_snippet)
    db.commit()
    db.refresh()
    return db_snippet

def get_snippet(db: Session, skip: int = 0, limit: int = 10 ):
    return db.query(models.Snippet ).offset(skip).limit(limit).all()