from fastapi import FastAPI
from app.api.routes import snippet
from app.db import models
from app.db.session import engine
from app.api.routes import users
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Code Editor API")

app.include_router(snippet.router, prefix="/snippets", tags=["snippets"])

app.include_router(users.router, prefix="/api/users", tags=["users"])
