from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Security

app = FastAPI()
router = APIRouter()


def get_current_user():
    ...


def get_db():
    ...


# ruleid: fastapi-object-route-without-auth-dependency
@app.get("/notes/{note_id}")
def read_note_bad(note_id: int):
    return {"id": note_id}


# ruleid: fastapi-object-route-without-auth-dependency
@router.delete("/projects/{project_id}")
async def delete_project_bad(project_id: str, hard: bool = False):
    return {"deleted": project_id}


# ruleid: fastapi-object-route-without-auth-dependency
@app.put("/users/{id}")
def update_user_bad(id, payload: dict):
    return payload


# ok: fastapi-object-route-without-auth-dependency
@app.get("/notes/{note_id}/safe")
def read_note_good(note_id: int, user=Depends(get_current_user)):
    return {"id": note_id, "owner": user}


# ok: fastapi-object-route-without-auth-dependency
@router.get("/projects/{project_id}")
async def read_project_good(project_id: str, user: dict = Depends(get_current_user)):
    return {"id": project_id}


# ok: fastapi-object-route-without-auth-dependency
@app.get("/tasks/{task_id}")
def read_task_annotated(task_id: int, user: Annotated[dict, Depends(get_current_user)]):
    return {"id": task_id}


# ok: fastapi-object-route-without-auth-dependency
@app.get("/admin/users/{user_id}")
def read_user_scoped(user_id: int, user: dict = Security(get_current_user, scopes=["admin"])):
    return {"id": user_id}


# ok: fastapi-object-route-without-auth-dependency
@app.delete("/items/{item_id}", dependencies=[Depends(get_current_user)])
def delete_item_route_dep(item_id: int):
    return {"deleted": item_id}


# ok: fastapi-object-route-without-auth-dependency
@app.get("/health")
def health():
    return {"ok": True}


# ok: fastapi-object-route-without-auth-dependency
@app.get("/search")
def search(q: str, limit: int = 10):
    return []
