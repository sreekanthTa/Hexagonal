from src.domain.todo import Todo
from src.ports.outbound import TodoRepositoryPort


class CreateTodoUseCase:
    def __init__(self, repo: TodoRepositoryPort):
        self.repo = repo

    def execute(self, todo: Todo) -> Todo:
        return self.repo.create_todo(todo)
