from src.ports.outbound import TodoRepositoryPort


class DeleteTodoUseCase:
    def __init__(self, repo: TodoRepositoryPort):
        self.repo = repo

    def execute(self, todo_id: int) -> bool:
        return self.repo.delete_todo(todo_id)
