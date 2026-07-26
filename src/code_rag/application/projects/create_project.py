from dataclasses import dataclass

from code_rag.domain.projects.entities import Project
from code_rag.domain.projects.exceptions import (
    ProjectAlreadyExistsError,
)
from code_rag.domain.projects.repositories import ProjectRepository
from code_rag.domain.projects.services import RepositoryPathResolver


@dataclass(frozen=True, slots=True)
class CreateProjectCommand:
    name: str
    repository_path: str


class CreateProjectUseCase:
    def __init__(
        self,
        project_repository: ProjectRepository,
        repository_path_resolver: RepositoryPathResolver,
    ) -> None:
        self._project_repository = project_repository
        self._repository_path_resolver = repository_path_resolver

    async def execute(
        self,
        command: CreateProjectCommand,
    ) -> Project:
        normalized_repository_path = (
            self._repository_path_resolver.resolve(
                command.repository_path
            )
        )

        existing_project = (
            await self._project_repository.get_by_repository_path(
                normalized_repository_path
            )
        )

        if existing_project is not None:
            raise ProjectAlreadyExistsError(
                normalized_repository_path
            )

        project = Project.create(
            name=command.name,
            repository_path=normalized_repository_path,
        )

        return await self._project_repository.add(project)