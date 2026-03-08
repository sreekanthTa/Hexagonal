from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.todo_service import TodoService
from domain.port import TodoServicePort
from adapters.in_memory_repo import InMemoryTodoRepo
from domain.model import Todo


class TodoCreate(BaseModel):
    title: str
    completed: bool = False


router = APIRouter()

todo_repo = InMemoryTodoRepo()
# depend on the abstract inbound port, not the concrete implementation
todo_service: TodoServicePort = TodoService(todo_repo)


@router.get("/todos")
def read_todos():
    # Call service use case — returns domain objects
    return todo_service.get_all_todos()


@router.get("/todos/{todo_id}")
def read_todo(todo_id: int):
    todo = todo_service.get_todo(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@router.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    # convert incoming schema to domain object; id will be assigned by repo
    domain_todo = Todo(id=0, title=todo.title, completed=todo.completed)
    return todo_service.create_todo(domain_todo)


@router.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoCreate):
    existing = todo_service.get_todo(todo_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Todo not found")
    domain_todo = Todo(id=todo_id, title=todo.title, completed=todo.completed)
    updated = todo_service.update_todo(domain_todo)
    return updated


@router.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    ok = todo_service.delete_todo(todo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todo not found")
    # FastAPI will return empty body for 204
    return None
