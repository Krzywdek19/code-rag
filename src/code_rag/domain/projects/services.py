from typing import Protocol


class RepositoryPathResolver(Protocol):
    def resolve(self, repository_path: str) -> str:
        """Validate and return a normalized repository path."""
        ...