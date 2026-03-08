from typing import List

from src.domain.todo import Todo
from src.ports.outbound import TodoRepositoryPort


class ListTodosUseCase:
    def __init__(self, repo: TodoRepositoryPort):
        self.repo = repo

    def execute(self) -> List[Todo]:
        return self.repo.list_todos()
