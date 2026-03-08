from typing import Optional

from src.domain.todo import Todo
from src.ports.outbound import TodoRepositoryPort


class UpdateTodoUseCase:
    def __init__(self, repo: TodoRepositoryPort):
        self.repo = repo

    def execute(self, todo: Todo) -> Optional[Todo]:
        return self.repo.update_todo(todo)
