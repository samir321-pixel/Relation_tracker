"""Test suite for the `check_migrations` management command."""
import typing
from typing import List, Tuple
from unittest import mock

import pytest
from django.db import models
from django.db.migrations.operations.models import AlterField, DeleteModel, RemoveField
from relation_tracker_app.management.commands.check_migrations import (
    EXCLUDED_MIGRATIONS,
)

if typing.TYPE_CHECKING:
    from django.db.migrations.operations.base import Operation

RISKY_MIGRATION: str = "0002_risky_migration"
RISKY_OPS: List["Operation"] = [
    DeleteModel(name="TestModel"),
    RemoveField(model_name="TestModel", name="old_field"),
    AlterField(
        model_name="TestModel", name="field", field=models.CharField(max_length=255)
    ),
]
EXPECTED_RISKY_RESULTS: List[Tuple[str, str]] = [
    (RISKY_MIGRATION, op.__class__.__name__) for op in RISKY_OPS
]


def test_check_risky_migrations_returns_expected_operations(
    mock_check_migrations_command, benchmark
):
    """
    Test that the command correctly identifies risky operations in a migration.

    Args:
        mock_command (Command): Instance of the management command, injected via pytest fixture.

    Asserts:
        That all risky operations are detected and returned in the expected format.
    """
    with (
        mock.patch.object(
            mock_check_migrations_command,
            "get_migration_names",
            return_value={RISKY_MIGRATION},
        ),
        mock.patch.object(
            mock_check_migrations_command,
            "get_migration_operations",
            return_value=RISKY_OPS,
        ),
    ):
        result = benchmark(
            lambda: mock_check_migrations_command.check_risky_migrations("dummy_app")
        )

    assert sorted(result) == sorted(EXPECTED_RISKY_RESULTS)


def test_check_risky_migrations_skips_excluded(
    mock_check_migrations_command, benchmark
):
    """
    Test that excluded migrations are properly skipped and not evaluated.

    Args:
        mock_command (Command): Instance of the management command, injected via pytest fixture.

    Asserts:
        That no operations are evaluated for excluded migrations.
        That the result is an empty list.
    """
    excluded_migration: str = "0003_skip_me"
    EXCLUDED_MIGRATIONS.append(excluded_migration)

    with (
        mock.patch.object(
            mock_check_migrations_command,
            "get_migration_names",
            return_value={excluded_migration},
        ),
        mock.patch.object(
            mock_check_migrations_command, "get_migration_operations"
        ) as mock_get_ops,
    ):
        result = benchmark(
            lambda: mock_check_migrations_command.check_risky_migrations("dummy_app")
        )

    # Assertions
    mock_get_ops.assert_not_called()  # It shouldn't even check operations
    assert result == []

    # Clean up for test isolation
    EXCLUDED_MIGRATIONS.remove(excluded_migration)


def test_handle_raises_exception_on_risky_migration_with_flag(
    mock_check_migrations_command, benchmark
):
    """
    Test that `handle()` raises an exception when risky migrations are found and `--throw-exception` is passed.

    Args:
        mock_command (Command): Instance of the management command, injected via pytest fixture.

    Asserts:
        That an Exception is raised with the correct error message.
    """
    risky_result: List[Tuple[str, str]] = [("0002_risky", "DeleteModel")]

    with (
        mock.patch.object(
            mock_check_migrations_command,
            "check_risky_migrations",
            return_value=risky_result,
        ),
        pytest.raises(Exception) as exc_info,
    ):
        benchmark(
            lambda: mock_check_migrations_command.handle(
                app_name="dummy_app", throw_exception=True
            )
        )

    assert "Breaking operations identified" in str(exc_info.value)
