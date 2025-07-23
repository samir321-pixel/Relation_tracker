"""This module defines a Django management command to check if all classes in."""
import ast
import os
from typing import List

from common.logger import BaseLogger
from common.service import LoggerEnforcerService
from django.core.management.base import BaseCommand, CommandError

TARGET_DIRECTORIES: List[str] = [
    "relation_tracker_backend/common/repositories",
    "relation_tracker_backend/relation_tracker_app/management",
]


class Command(BaseCommand):
    """Management command to check if all classes in target folders use BaseLogger."""

    help: str = "Ensure all classes in target folders use BaseLogger."

    def __init__(self):
        """
        Initialize the Command with the logger.

        The logger is a BaseLogger instance that logs messages with the class
        name and module name of the Command instance.
        """
        super().__init__()
        self.logger = BaseLogger(instance=self)

    def handle(self, *args: tuple, **kwargs: dict) -> None:
        """
        Check all classes in target folders for BaseLogger usage.

        Collects the list of classes that are missing BaseLogger usage and logs
        them as errors. If any errors are found, raises a CommandError.

        Args:
            *args: Ignored.
            **kwargs: Ignored.

        Raises:
            CommandError: If any classes are missing BaseLogger usage.
        """
        errors = self._collect_logger_errors()

        if errors:
            self._report_errors(errors)
            raise CommandError("Some classes are missing BaseLogger usage.")
        else:
            self.logger.log_function_entry("All classes use BaseLogger.")

    def _collect_logger_errors(self) -> List[str]:
        """
        Collect the names of classes that are missing BaseLogger usage.

        Returns:
            A list of strings where each string is a class name followed by the
            file path of the class, separated by " in ".
        """
        base_dir = os.getcwd()
        errors = []

        for rel_path in TARGET_DIRECTORIES:
            abs_path = os.path.join(base_dir, rel_path.replace("/", os.sep))

            if not os.path.exists(abs_path):
                self.logger.log_function_entry(f"Path not found: {abs_path}")
                continue

            for dirpath, _, filenames in os.walk(abs_path):
                for file in filenames:
                    if file.endswith(".py") and not file.startswith("__"):
                        file_path = os.path.join(dirpath, file)
                        missing_classes = self._get_classes_missing_logger(file_path)
                        errors.extend(
                            f"{cls} in {file_path}" for cls in missing_classes
                        )

        return errors

    def _get_classes_missing_logger(self, file_path: str) -> List[str]:
        """
        Find classes in a file that are missing BaseLogger usage.

        Parse the given file, traverse the AST, and use the LoggerEnforcerService
        to detect if any classes are missing BaseLogger usage.

        Args:
            file_path: The path of the file to check.

        Returns:
            A list of class names (as strings) that are missing BaseLogger usage.
        """
        with open(file_path, "r", encoding="utf-8") as f:
            file_content = f.read()

        tree = ast.parse(file_content, filename=file_path)
        service = LoggerEnforcerService()
        service.visit(tree)

        return [
            cls
            for cls, has_logger in service.class_logger_map.items()
            if not has_logger
        ]

    def _report_errors(self, errors: List[str]) -> None:
        """
        Report the classes that are missing BaseLogger usage.

        Logs the missing classes as an error with the class name and module
        name of the Command instance.

        Args:
            errors (List[str]): The list of classes that are missing BaseLogger
                usage.
        """
        for err in errors:
            self.logger.log_function_entry(f"Missing BaseLogger: {err}")
