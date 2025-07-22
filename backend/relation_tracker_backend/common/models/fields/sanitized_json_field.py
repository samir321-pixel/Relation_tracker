"""Custom subclass of Django's JSONField that includes a sanitization feature."""
import json
from typing import Callable, Dict, Tuple

from django.db import connection as db_connection
from django.db.models import JSONField


class SanitizedJSONField(JSONField):
    """
    Custom JSONField subclass that provides an automatic sanitization feature.

    Attributes:
        description (str): A brief description of the field, defaulting to "A JSON
        field that runs a given sanitization method before saving into database."
    """

    description: str = "A JSON field that runs a given sanitization method before saving into database."

    def __init__(self, *args: str, sanitizer: Callable[[dict], dict], **kwargs: str):
        """
        Initialize the SanitizedJSONField class.

        Parameters:
        args: str
            Positional arguments passed to the parent class initialization.
        sanitizer: Callable[[dict], dict]
            A callable function that takes a dictionary as input and returns a sanitized
            dictionary.
        kwargs: str
            Additional keyword arguments passed to the parent class initialization.
        """
        super(SanitizedJSONField, self).__init__(*args, **kwargs)
        self._sanitizer_method = sanitizer

    def deconstruct(self) -> Tuple:
        """
        Construct a deconstructed representation of the object for serialization.

        Returns:
            Tuple: A tuple containing the name, path, arguments, and keyword arguments
            for reconstructing the object.

        Arguments:
            No arguments are required for this method.

        Return Type:
            A tuple with the serialized representation of the object.
        """
        name, path, args, kwargs = super().deconstruct()
        if self._sanitizer_method:
            kwargs["sanitizer"] = self._sanitizer_method
        return name, path, args, kwargs

    def get_db_prep_save(self, value: Dict, connection: db_connection) -> dict:
        """
        Prepare the value for saving into the database.

        Parameters:
            value (Dict): The value to be prepared for saving.
            connection (db_connection): The database connection object.

        Returns:
            Any: The prepared value suitable for saving in the database.
        """
        if self._sanitizer_method:
            value = self._sanitizer_method(value)
        return (
            json.dumps(value)
            if value is None or type(value) in [dict, str, bool]
            else super().get_db_prep_save(value, connection)
        )
