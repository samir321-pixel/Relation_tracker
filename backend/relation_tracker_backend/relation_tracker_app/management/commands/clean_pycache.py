"""This module provides a Django management command to recursively remove all __pycache__ directories."""
import os
import shutil
import typing

import structlog
from django.core.management.base import BaseCommand

logger = structlog.get_logger(__name__)


class Command(BaseCommand):
    """Django management command to recursively remove all __pycache__ directories."""

    help: str = (
        "Recursively remove all __pycache__ directories from the Django project."
    )

    TARGET_DIR_NAME: str = "__pycache__"

    def handle(self, *args: typing.Any, **kwargs: typing.Any) -> None:
        """Delete all __pycache__ directories from the Django project.

        Args:
            *args: Any positional arguments. Currently not used.
            *kwargs: Any keyword arguments. Currently not used.
        """
        logger.info(
            f"Initialized {self.__class__.__name__}:{self.__module__.split('.')[-1]}."
        )
        project_root: str = os.getcwd()
        pycache_paths: typing.List[str] = self._find_pycache_dirs(project_root)

        if not pycache_paths:
            self.stdout.write(self.style.WARNING("No __pycache__ directories found."))
            return

        deleted_count: int = self._delete_dirs(pycache_paths)
        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully deleted {deleted_count} __pycache__ directories."
            )
        )

    def _find_pycache_dirs(self, root_path: str) -> typing.List[str]:
        """
        Find all __pycache__ directories under the given root path.

        Args:
            root_path (str): The root directory to start scanning from.

        Returns:
            List[str]: A list of paths of __pycache__ directories found.
        """
        pycache_dirs: typing.List[str] = []
        for root, dirs, _ in os.walk(root_path):
            if self.TARGET_DIR_NAME in dirs:
                pycache_dirs.append(os.path.join(root, self.TARGET_DIR_NAME))
        return pycache_dirs

    def _delete_dirs(self, dirs: typing.List[str]) -> int:
        """
        Delete the given directories and logs status.

        Args:
            dirs (List[str]): List of directory paths to delete.

        Returns:
            int: Number of successfully deleted directories.
        """
        deleted: int = 0
        for path in dirs:
            try:
                shutil.rmtree(path)
                self.stdout.write(self.style.SUCCESS(f"Deleted: {path}"))
                deleted += 1
            except Exception as e:
                self.stderr.write(f"Error deleting {path}: {e}")
        return deleted
