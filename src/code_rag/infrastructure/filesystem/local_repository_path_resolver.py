import os
from pathlib import Path

from code_rag.domain.projects.exceptions import (
    InvalidRepositoryPathError,
)


class LocalRepositoryPathResolver:
    def resolve(self, repository_path: str) -> str:
        raw_path = repository_path.strip()

        if not raw_path:
            raise InvalidRepositoryPathError(
                repository_path=repository_path,
                reason="the value cannot be empty.",
            )

        candidate = Path(raw_path).expanduser()

        try:
            resolved_path = candidate.resolve(strict=True)
        except FileNotFoundError as error:
            raise InvalidRepositoryPathError(
                repository_path=repository_path,
                reason="the path does not exist.",
            ) from error
        except (OSError, RuntimeError) as error:
            raise InvalidRepositoryPathError(
                repository_path=repository_path,
                reason="the path could not be resolved.",
            ) from error

        if not resolved_path.is_dir():
            raise InvalidRepositoryPathError(
                repository_path=repository_path,
                reason="the path does not point to a directory.",
            )

        if not os.access(resolved_path, os.R_OK | os.X_OK):
            raise InvalidRepositoryPathError(
                repository_path=repository_path,
                reason="the directory is not readable.",
            )

        return os.path.normcase(str(resolved_path))