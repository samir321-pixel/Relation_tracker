"""
Represent a custom Django model field for validating file names.

This module defines a specialized Django CharField subclass designed
to validate file names with specific length constraints. The field
applies a maximum length of 50 characters by default and uses a
MinLengthValidator to enforce a minimum length. The module is useful
in applications requiring file name validation and constraints within
database models.

Classes:
    FileNameField: A CharField subclass for enforcing configurable
    minimum and default maximum lengths on file names.
"""
from common.enums import BaseCharLenghts
from django.core.validators import MinLengthValidator
from django.db.models import CharField


class FileNameField(CharField):
    """
    Represent a field for storing file names with length validation.

    The FileNameField inherits from CharField and includes additional logic to enforce
    a minimum length for the file name, with a default maximum length of 50 characters.
    This is particularly useful for scenarios where file name validation logic is necessary.

    Attributes:
        validators (list): List of validators for the field. Includes a MinLengthValidator
            to ensure the file name meets minimum length requirements.

    Args:
        *args (tuple): Positional arguments forwarded to the base CharField class.
        min_length (int): Minimum allowable length for file names. Defaults to CHAR_LEN_5.
        **kwargs (dict): Additional keyword arguments forwarded to the base CharField class.
    """

    def __init__(
        self, *args: tuple, min_length: int = BaseCharLenghts.CHAR_LEN_5, **kwargs: dict
    ):
        """
        Initialize an instance of the class.

        This constructor sets a maximum length for the field and ensures a minimum
        length validator is appended to the field. It uses input arguments to set up
        the field, while overriding the maximum length.

        Arguments:
            *args (tuple): Positional arguments forwarded to the parent class
                constructor.
            min_length (int): Minimum length for the field validation. Defaults to
                CHAR_LEN_5 defined in BaseCharLengths.
            **kwargs (dict): Keyword arguments forwarded to the parent class
                constructor.
        """
        kwargs["max_length"] = BaseCharLenghts.CHAR_LEN_50
        super().__init__(*args, **kwargs)
        self.validators.append(MinLengthValidator(min_length))
