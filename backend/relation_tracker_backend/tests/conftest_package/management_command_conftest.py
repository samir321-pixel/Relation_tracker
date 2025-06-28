"""Conftest for management commands."""
import pytest
from relation_tracker_app.management.commands import (
    CheckMigrationsCommand,
    CleanPycacheCommand,
)


@pytest.fixture
def mock_check_migrations_command() -> "CheckMigrationsCommand":
    """Provide an instance of CheckMigrationsCommand for testing.

    Returns:
        CheckMigrationsCommand: An instance of the CheckMigrationsCommand.
    """
    return CheckMigrationsCommand()


@pytest.fixture
def mock_clean_pycache_command() -> "CleanPycacheCommand":
    """Provide an instance of CleanPycacheCommand for testing.

    Returns:
        CleanPycacheCommand: An instance of the CleanPycacheCommand.
    """
    return CleanPycacheCommand()
