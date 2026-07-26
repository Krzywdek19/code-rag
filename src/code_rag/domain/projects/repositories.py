from typing import Protocol
from uuid import UUID

from code_rag.domain.projects.entities import Project


class ProjectRepository(Protocol):
    async def add(self, project: Project) -> Project:
        """Persist a new project."""
        ...

    async def get_by_id(self, project_id: UUID) -> Project | None:
        """Return a project by its identifier."""
        ...

    async def get_by_repository_path(
        self,
        repository_path: str,
    ) -> Project | None:
        """Return a project using the normalized repository path."""
        ...

    async def list_all(self) -> list[Project]:
        """Return all projects."""
        ...

    async def delete(self, project_id: UUID) -> bool:
        """Delete a project and return whether it existed."""
        ...