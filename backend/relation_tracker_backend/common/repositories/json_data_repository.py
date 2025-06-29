"""This module provides a repository for safely accessing and modifying JSON fields from a model instance."""
import typing
from typing import Any

from common.logger import BaseLogger

if typing.TYPE_CHECKING:
    from common.models import JSONDataModel


class JSONDataRepository:
    """Repository for safely accessing and modifying JSON fields from a model instance."""

    def __init__(self, model_instance: "JSONDataModel"):
        """
        Initialize the repository with the given model instance.

        Args:
            model_instance (JSONDataModel): The model instance to access and modify.
        """
        super().__init__()
        self.model = model_instance
        self.logger = BaseLogger(instance=self)

    def get_value_from_json_data(self, key: str, default: Any = None) -> Any:
        """Fetch value from json_data.

        Args:
            key (str): The key to fetch the value from.
            default (Any, optional): The default value to return if the key is not present. Defaults to None.

        Returns:
            Any: The fetched value or the default value if the key is not present.
        """
        return self.model.json_data.get(key, default)

    def update_value_in_json_data(self, items: dict[str, Any]) -> None:
        """Update multiple key-value pairs in json_data.

        Args:
            items (dict[str, Any]): A dictionary of key-value pairs to update the JSON data.
        """
        if not self.model.json_data:
            self.model.json_data = {}
        self.model.json_data.update(items)

    def delete_value_from_json_data(self, key: str) -> None:
        """Delete a value from the json_data field by key.

        Args:
            key (str): The key for the value to be deleted.
        """
        if key in self.model.json_data:
            del self.model.json_data[key]

    def clear_json_data(self) -> None:
        """Clear the json_data field."""
        self.model.json_data = {}

    def get_value_from_private_json_data(self, key: str, default: Any = None) -> Any:
        """Fetch value from private_json_data.

        Args:
            key (str): The key to fetch the value from.
            default (Any, optional): The default value to return if the key is not present. Defaults to None.

        Returns:
            Any: The fetched value or the default value if the key is not present.
        """
        return self.model.private_json_data.get(key, default)

    def update_value_from_private_json_data(self, items: dict[str, Any]) -> None:
        """Update private_json_data with the provided key-value pairs.

        Args:
            items (dict[str, Any]): A dictionary of key-value pairs to update the private JSON data.
        """
        if not self.model.private_json_data:
            self.model.private_json_data = {}
        self.model.private_json_data.update(items)

    def delete_value_from_private_json_data(self, key: str) -> None:
        """Delete a value from the private_json_data field by key.

        Args:
            key (str): The key for the value to be deleted.
        """
        if key in self.model.private_json_data:
            del self.model.private_json_data[key]

    def clear_private_json_data(self) -> None:
        """Clear the private_json_data field.

        The private_json_data field is reset to an empty dictionary.

        Args: None
        Returns: None
        """
        self.model.private_json_data = {}
