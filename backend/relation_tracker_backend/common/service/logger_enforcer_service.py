"""This module defines a service to enforce the usage of `BaseLogger` in classes."""
import ast

from ..logger import BaseLogger

BASE_LOGGER_NAME: str = BaseLogger.__name__


class LoggerEnforcerService(ast.NodeVisitor):
    """Service to enforce the usage of BaseLogger in classes."""

    def __init__(self):
        """Initialize the LoggerEnforcerService."""
        self.class_logger_map = {}
        self._current_class = None

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """
        Visit a class definition node in the AST.

        This method sets the current class name being processed and initializes
        a map entry for the class with a default value indicating that a logger
        has not been found.

        Args:
            node (ast.ClassDef): The class definition node being visited.

        Returns:
            None
        """
        self._current_class = node.name
        self.class_logger_map[self._current_class] = False
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        """
        Visit a function/method call inside a class.

        This method checks if the call is to the BaseLogger class or one of its
        methods. If it is, the method sets the value in the class_logger_map for
        the current class to True.

        Args:
            node (ast.Call): The node representing the function/method call.

        Returns:
            None
        """
        if not self._current_class:
            # If the current class is None, then there is no class to check.
            return

        if isinstance(node.func, ast.Name) and node.func.id == BASE_LOGGER_NAME:
            # If the call is to the BaseLogger class, set the map value to True.
            self.class_logger_map[self._current_class] = True

        elif (
            isinstance(node.func, ast.Attribute) and node.func.attr == BASE_LOGGER_NAME
        ):
            # If the call is to a BaseLogger method, set the map value to True.
            self.class_logger_map[self._current_class] = True

        self.generic_visit(node)
