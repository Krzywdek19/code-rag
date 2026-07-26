from code_rag.domain.projects.entities import Project
from code_rag.domain.projects.repositories import ProjectRepository


class ListProjectsUseCase:
    def __init__(
        self,
        project_repository: ProjectRepository,
    ) -> None:
        self._project_repository = project_repository

    async def execute(self) -> list[Project]:
        return await self._project_repository.list_all()