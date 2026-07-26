from uuid import UUID


class ProjectError(Exception):
    """Base exception for project-related errors."""


class ProjectNotFoundError(ProjectError):
    def __init__(self, project_id: UUID) -> None:
        super().__init__(f"Project with ID '{project_id}' was not found.")
        self.project_id = project_id


class ProjectAlreadyExistsError(ProjectError):
    def __init__(self, repository_path: str) -> None:
        super().__init__(
            "A project using repository path "
            f"'{repository_path}' already exists."
        )
        self.repository_path = repository_path


class InvalidRepositoryPathError(ProjectError):
    def __init__(
        self,
        repository_path: str,
        reason: str,
    ) -> None:
        super().__init__(
            f"Repository path '{repository_path}' is invalid: {reason}"
        )
        self.repository_path = repository_path
        self.reason = reason


class InvalidProjectNameError(ProjectError):
    def __init__(self, reason: str) -> None:
        super().__init__(f"Project name is invalid: {reason}")
        self.reason = reason