from typing import Optional

from src.domain.todo import Todo
from src.ports.outbound import TodoRepositoryPort


class GetTodoUseCase:
    def __init__(self, repo: TodoRepositoryPort):
        self.repo = repo

    def execute(self, todo_id: int) -> Optional[Todo]:
        return self.repo.get_todo(todo_id)
