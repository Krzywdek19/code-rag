from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from code_rag.domain.projects.entities import Project, ProjectStatus
from code_rag.domain.projects.exceptions import (
    ProjectAlreadyExistsError,
)
from code_rag.infrastructure.database.models.project import ProjectModel


class SqlAlchemyProjectRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, project: Project) -> Project:
        model = ProjectModel(
            id=project.id,
            name=project.name,
            repository_path=project.repository_path,
            status=project.status.value,
            created_at=project.created_at,
            updated_at=project.updated_at,
        )

        self._session.add(model)

        try:
            await self._session.commit()
        except IntegrityError as error:
            await self._session.rollback()

            raise ProjectAlreadyExistsError(
                project.repository_path
            ) from error

        await self._session.refresh(model)

        return self._to_domain(model)

    async def get_by_id(
        self,
        project_id: UUID,
    ) -> Project | None:
        statement = select(ProjectModel).where(
            ProjectModel.id == project_id
        )

        result = await self._session.execute(statement)
        model = result.scalar_one_or_none()

        if model is None:
            return None

        return self._to_domain(model)

    async def get_by_repository_path(
        self,
        repository_path: str,
    ) -> Project | None:
        statement = select(ProjectModel).where(
            ProjectModel.repository_path == repository_path
        )

        result = await self._session.execute(statement)
        model = result.scalar_one_or_none()

        if model is None:
            return None

        return self._to_domain(model)

    async def list_all(self) -> list[Project]:
        statement = select(ProjectModel).order_by(
            ProjectModel.created_at.desc(),
            ProjectModel.id.asc(),
        )

        result = await self._session.execute(statement)
        models = result.scalars().all()

        return [
            self._to_domain(model)
            for model in models
        ]

    async def delete(self, project_id: UUID) -> bool:
        statement = delete(ProjectModel).where(
            ProjectModel.id == project_id
        )

        result = await self._session.execute(statement)
        await self._session.commit()

        return bool(result.rowcount)

    @staticmethod
    def _to_domain(model: ProjectModel) -> Project:
        return Project(
            id=model.id,
            name=model.name,
            repository_path=model.repository_path,
            status=ProjectStatus(model.status),
            created_at=model.created_at,
            updated_at=model.updated_at,
        )