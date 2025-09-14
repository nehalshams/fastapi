
from sqlalchemy import Column, Integer, String, Text, DateTime, func
from app.db.base import Base

class Snippet(Base):
    __tablename__ = "snippets"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    language = Column(String(50), nullable=False)
    code = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
