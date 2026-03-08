from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.domain.todo import Todo
from src.adapters.repo import InMemoryTodoRepo


class TodoCreate(BaseModel):
    title: str
    completed: bool = False


router = APIRouter()

# wire repository and use cases
todo_repo = InMemoryTodoRepo()

from src.application.use_cases.list_todos import ListTodosUseCase
from src.application.use_cases.get_todo import GetTodoUseCase
from src.application.use_cases.create_todo import CreateTodoUseCase
from src.application.use_cases.update_todo import UpdateTodoUseCase
from src.application.use_cases.delete_todo import DeleteTodoUseCase

list_usecase = ListTodosUseCase(todo_repo)
get_usecase = GetTodoUseCase(todo_repo)
create_usecase = CreateTodoUseCase(todo_repo)
update_usecase = UpdateTodoUseCase(todo_repo)
delete_usecase = DeleteTodoUseCase(todo_repo)


@router.get("/todos")
def read_todos():
    return list_usecase.execute()


@router.get("/todos/{todo_id}")
def read_todo(todo_id: int):
    todo = get_usecase.execute(todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@router.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    domain_todo = Todo(id=0, title=todo.title, completed=todo.completed)
    return create_usecase.execute(domain_todo)


@router.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoCreate):
    existing = get_usecase.execute(todo_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Todo not found")
    domain_todo = Todo(id=todo_id, title=todo.title, completed=todo.completed)
    return update_usecase.execute(domain_todo)


@router.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int):
    ok = delete_usecase.execute(todo_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Todo not found")
    return None
