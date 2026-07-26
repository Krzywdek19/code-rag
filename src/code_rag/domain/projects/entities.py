from dataclasses import dataclass
from datetime import datetime, timezone
from enum import StrEnum
from uuid import UUID, uuid4

from code_rag.domain.projects.exceptions import InvalidProjectNameError


MAX_PROJECT_NAME_LENGTH = 120


class ProjectStatus(StrEnum):
    CREATED = "created"
    INDEXING = "indexing"
    READY = "ready"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class Project:
    id: UUID
    name: str
    repository_path: str
    status: ProjectStatus
    created_at: datetime
    updated_at: datetime

    @classmethod
    def create(
        cls,
        name: str,
        repository_path: str,
    ) -> "Project":
        normalized_name = cls._normalize_name(name)
        current_time = datetime.now(timezone.utc)

        return cls(
            id=uuid4(),
            name=normalized_name,
            repository_path=repository_path,
            status=ProjectStatus.CREATED,
            created_at=current_time,
            updated_at=current_time,
        )

    @staticmethod
    def _normalize_name(name: str) -> str:
        normalized_name = name.strip()

        if not normalized_name:
            raise InvalidProjectNameError(
                "the value cannot be empty."
            )

        if len(normalized_name) > MAX_PROJECT_NAME_LENGTH:
            raise InvalidProjectNameError(
                f"the value cannot exceed "
                f"{MAX_PROJECT_NAME_LENGTH} characters."
            )

        return normalized_name