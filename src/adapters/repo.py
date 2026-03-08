from typing import List, Optional

from src.domain.todo import Todo
from src.ports.outbound import TodoRepositoryPort


class InMemoryTodoRepo(TodoRepositoryPort):

    def __init__(self):
        self.todos: List[Todo] = [
            Todo(id=1, title="Study hexagonal architecture", completed=False),
            Todo(id=2, title="Write FastAPI code", completed=False),
        ]
        self._next_id = 3

    def list_todos(self) -> List[Todo]:
        return list(self.todos)

    def get_todo(self, todo_id: int) -> Optional[Todo]:
        for t in self.todos:
            if t.id == todo_id:
                return t
        return None

    def create_todo(self, todo: Todo) -> Todo:
        todo.id = self._next_id
        self._next_id += 1
        self.todos.append(todo)
        return todo

    def update_todo(self, todo: Todo) -> Optional[Todo]:
        for idx, t in enumerate(self.todos):
            if t.id == todo.id:
                self.todos[idx] = todo
                return todo
        return None

    def delete_todo(self, todo_id: int) -> bool:
        for idx, t in enumerate(self.todos):
            if t.id == todo_id:
                del self.todos[idx]
                return True
        return False
