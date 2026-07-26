import pytest

from code_rag.domain.projects.entities import Project
from code_rag.domain.projects.exceptions import (
    InvalidProjectNameError,
)


def test_project_create_normalizes_name() -> None:
    project = Project.create(
        name="  Example project  ",
        repository_path="/example",
    )

    assert project.name == "Example project"


def test_project_create_rejects_empty_name() -> None:
    with pytest.raises(
        InvalidProjectNameError,
        match="the value cannot be empty",
    ):
        Project.create(
            name="   ",
            repository_path="/example",
        )


def test_project_create_rejects_name_longer_than_limit() -> None:
    with pytest.raises(
        InvalidProjectNameError,
        match="cannot exceed 120 characters",
    ):
        Project.create(
            name="a" * 121,
            repository_path="/example",
        )