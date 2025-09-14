from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.snippet import SnippetOut, SnippetCreate
from app.crud import snippet as crud


router = APIRouter()


@router.post("/snippet", response_model=SnippetOut)
def create_snippet(snippet: SnippetCreate, db: Session = Depends(get_db)):
    return crud.create_snippet(db, snippet)


@router.get('/snippet', response_model=list[SnippetOut])
def get_snippet(db: Session =Depends(get_db), skip: int = 0, limit: int = 10):
    return crud.get_snippet(db, skip, limit)