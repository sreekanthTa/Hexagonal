from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.todo import Todo


class TodoRepositoryPort(ABC):
    """Outbound port: repository operations used by the application."""

    @abstractmethod
    def list_todos(self) -> List[Todo]:
        ...

    @abstractmethod
    def get_todo(self, todo_id: int) -> Optional[Todo]:
        ...

    @abstractmethod
    def create_todo(self, todo: Todo) -> Todo:
        ...

    @abstractmethod
    def update_todo(self, todo: Todo) -> Optional[Todo]:
        ...

    @abstractmethod
    def delete_todo(self, todo_id: int) -> bool:
        ...
