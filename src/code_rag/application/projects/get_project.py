from uuid import UUID

from code_rag.domain.projects.entities import Project
from code_rag.domain.projects.exceptions import ProjectNotFoundError
from code_rag.domain.projects.repositories import ProjectRepository


class GetProjectUseCase:
    def __init__(
        self,
        project_repository: ProjectRepository,
    ) -> None:
        self._project_repository = project_repository

    async def execute(self, project_id: UUID) -> Project:
        project = await self._project_repository.get_by_id(project_id)

        if project is None:
            raise ProjectNotFoundError(project_id)

        return project