import os
from pathlib import Path

import pytest

from code_rag.domain.projects.exceptions import (
    InvalidRepositoryPathError,
)
from code_rag.infrastructure.filesystem.local_repository_path_resolver import (
    LocalRepositoryPathResolver,
)


def test_resolver_returns_normalized_absolute_directory_path(
    tmp_path: Path,
) -> None:
    resolver = LocalRepositoryPathResolver()

    result = resolver.resolve(str(tmp_path))

    assert result == os.path.normcase(str(tmp_path.resolve()))


def test_resolver_rejects_empty_path() -> None:
    resolver = LocalRepositoryPathResolver()

    with pytest.raises(
        InvalidRepositoryPathError,
        match="the value cannot be empty",
    ):
        resolver.resolve("   ")


def test_resolver_rejects_missing_path(
    tmp_path: Path,
) -> None:
    resolver = LocalRepositoryPathResolver()
    missing_path = tmp_path / "missing"

    with pytest.raises(
        InvalidRepositoryPathError,
        match="the path does not exist",
    ):
        resolver.resolve(str(missing_path))


def test_resolver_rejects_file_path(
    tmp_path: Path,
) -> None:
    resolver = LocalRepositoryPathResolver()
    file_path = tmp_path / "example.py"
    file_path.write_text("print('example')", encoding="utf-8")

    with pytest.raises(
        InvalidRepositoryPathError,
        match="does not point to a directory",
    ):
        resolver.resolve(str(file_path))