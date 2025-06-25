"""Conftest for project."""
import pytest
from relation_tracker_app.management.commands.check_migrations import Command


@pytest.fixture
def mock_command():
    """
    Pytest fixture to create and return an instance of the custom Django management Command.

    Returns:
        Command: An instance of the Command class used for testing.
    """
    return Command()
