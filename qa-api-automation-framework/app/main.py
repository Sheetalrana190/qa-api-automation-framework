from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, List

app = FastAPI(title="Sample QA API", version="1.0.0")

class UserIn(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    email: str = Field(..., min_length=5, max_length=120)

class User(UserIn):
    id: int

_db: Dict[int, User] = {}
_next_id = 1

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users", response_model=List[User])
def list_users():
    return list(_db.values())

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id not in _db:
        raise HTTPException(status_code=404, detail="User not found")
    return _db[user_id]

@app.post("/users", response_model=User, status_code=201)
def create_user(payload: UserIn):
    global _next_id
    user = User(id=_next_id, **payload.model_dump())
    _db[_next_id] = user
    _next_id += 1
    return user

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id not in _db:
        raise HTTPException(status_code=404, detail="User not found")
    del _db[user_id]
    return None
