from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.todo import Todo


class ListTodosPort(ABC):
    @abstractmethod
    def execute(self) -> List[Todo]:
        ...


class GetTodoPort(ABC):
    @abstractmethod
    def execute(self, todo_id: int) -> Optional[Todo]:
        ...


class CreateTodoPort(ABC):
    @abstractmethod
    def execute(self, todo: Todo) -> Todo:
        ...


class UpdateTodoPort(ABC):
    @abstractmethod
    def execute(self, todo: Todo) -> Optional[Todo]:
        ...


class DeleteTodoPort(ABC):
    @abstractmethod
    def execute(self, todo_id: int) -> bool:
        ...
