import asyncio
from pathlib import Path
from uuid import UUID, uuid4

import pytest

from code_rag.application.projects.create_project import (
    CreateProjectCommand,
    CreateProjectUseCase,
)
from code_rag.application.projects.delete_project import (
    DeleteProjectUseCase,
)
from code_rag.application.projects.get_project import GetProjectUseCase
from code_rag.application.projects.list_projects import (
    ListProjectsUseCase,
)
from code_rag.domain.projects.entities import Project
from code_rag.domain.projects.exceptions import (
    ProjectAlreadyExistsError,
    ProjectNotFoundError,
)


class InMemoryProjectRepository:
    def __init__(self) -> None:
        self.projects: dict[UUID, Project] = {}

    async def add(self, project: Project) -> Project:
        self.projects[project.id] = project
        return project

    async def get_by_id(
        self,
        project_id: UUID,
    ) -> Project | None:
        return self.projects.get(project_id)

    async def get_by_repository_path(
        self,
        repository_path: str,
    ) -> Project | None:
        return next(
            (
                project
                for project in self.projects.values()
                if project.repository_path == repository_path
            ),
            None,
        )

    async def list_all(self) -> list[Project]:
        return list(self.projects.values())

    async def delete(self, project_id: UUID) -> bool:
        return self.projects.pop(project_id, None) is not None


class StubRepositoryPathResolver:
    def __init__(self, resolved_path: str) -> None:
        self.resolved_path = resolved_path

    def resolve(self, repository_path: str) -> str:
        return self.resolved_path


def test_create_project_persists_normalized_project(
    tmp_path: Path,
) -> None:
    repository = InMemoryProjectRepository()
    normalized_path = str(tmp_path.resolve())

    use_case = CreateProjectUseCase(
        project_repository=repository,
        repository_path_resolver=StubRepositoryPathResolver(
            normalized_path
        ),
    )

    project = asyncio.run(
        use_case.execute(
            CreateProjectCommand(
                name="  Example project  ",
                repository_path="./example",
            )
        )
    )

    assert project.name == "Example project"
    assert project.repository_path == normalized_path
    assert repository.projects[project.id] == project


def test_create_project_rejects_duplicate_repository_path(
    tmp_path: Path,
) -> None:
    repository = InMemoryProjectRepository()
    normalized_path = str(tmp_path.resolve())

    existing_project = Project.create(
        name="Existing project",
        repository_path=normalized_path,
    )

    asyncio.run(repository.add(existing_project))

    use_case = CreateProjectUseCase(
        project_repository=repository,
        repository_path_resolver=StubRepositoryPathResolver(
            normalized_path
        ),
    )

    with pytest.raises(ProjectAlreadyExistsError):
        asyncio.run(
            use_case.execute(
                CreateProjectCommand(
                    name="Duplicate project",
                    repository_path=normalized_path,
                )
            )
        )


def test_get_project_returns_existing_project(
    tmp_path: Path,
) -> None:
    repository = InMemoryProjectRepository()

    project = Project.create(
        name="Example project",
        repository_path=str(tmp_path),
    )

    asyncio.run(repository.add(project))

    use_case = GetProjectUseCase(repository)

    result = asyncio.run(use_case.execute(project.id))

    assert result == project


def test_get_project_raises_error_when_project_does_not_exist() -> None:
    repository = InMemoryProjectRepository()
    use_case = GetProjectUseCase(repository)
    missing_project_id = uuid4()

    with pytest.raises(ProjectNotFoundError):
        asyncio.run(use_case.execute(missing_project_id))


def test_list_projects_returns_all_projects(
    tmp_path: Path,
) -> None:
    repository = InMemoryProjectRepository()

    first_project = Project.create(
        name="First project",
        repository_path=str(tmp_path / "first"),
    )

    second_project = Project.create(
        name="Second project",
        repository_path=str(tmp_path / "second"),
    )

    asyncio.run(repository.add(first_project))
    asyncio.run(repository.add(second_project))

    use_case = ListProjectsUseCase(repository)

    result = asyncio.run(use_case.execute())

    assert result == [
        first_project,
        second_project,
    ]


def test_delete_project_removes_existing_project(
    tmp_path: Path,
) -> None:
    repository = InMemoryProjectRepository()

    project = Project.create(
        name="Example project",
        repository_path=str(tmp_path),
    )

    asyncio.run(repository.add(project))

    use_case = DeleteProjectUseCase(repository)

    asyncio.run(use_case.execute(project.id))

    assert project.id not in repository.projects


def test_delete_project_raises_error_when_project_does_not_exist() -> None:
    repository = InMemoryProjectRepository()
    use_case = DeleteProjectUseCase(repository)
    missing_project_id = uuid4()

    with pytest.raises(ProjectNotFoundError):
        asyncio.run(use_case.execute(missing_project_id))