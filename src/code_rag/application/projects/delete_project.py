from uuid import UUID

from code_rag.domain.projects.exceptions import ProjectNotFoundError
from code_rag.domain.projects.repositories import ProjectRepository


class DeleteProjectUseCase:
    def __init__(
        self,
        project_repository: ProjectRepository,
    ) -> None:
        self._project_repository = project_repository

    async def execute(self, project_id: UUID) -> None:
        was_deleted = await self._project_repository.delete(project_id)

        if not was_deleted:
            raise ProjectNotFoundError(project_id)