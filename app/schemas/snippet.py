from pydantic import BaseModel
from datetime import datetime


class SnippetBase(BaseModel):
    title: str
    language: str
    code: str
    
class SnippetCreate(SnippetBase):
    pass

class SnippetOut(SnippetBase):
    id: int
    created_at: datetime
    
    class Config:
        orm_mode = True