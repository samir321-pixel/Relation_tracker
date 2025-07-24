"""
Provide a custom character field with specific constraints for name validation.

This module defines a class that extends the Django CharField to include
additional validation for names. It enforces minimum and maximum character
lengths, along with customizable error messages for validation issues.

Classes:
    NameField: A subclass of CharField with added constraints for minimum
        length, maximum length, and characters validation.
"""
from common.enums import BaseCharLenghts
from common.validators import ValidateUnwantedCharacters
from django.core.validators import MinLengthValidator
from django.db.models import CharField


class NameField(CharField):
    """
    Define a custom character field with specific constraints.

    This field is a subclass of CharField that incorporates additional
    validators and predefined settings for handling names. It enforces
    a minimum and maximum character length, along with custom error
    messages for validation failures.

    Attributes:
        validators: A list of validators applied to the field, which includes a
            minimum length validator and a validator for unwanted characters.

    Args:
        *args (tuple): Additional positional arguments passed to the parent CharField.
        min_length (int): Specifies the minimum allowable length for the field. Defaults
            to the constant BaseCharLenghts.CHAR_LEN_3.
        **kwargs (dict): Additional keyword arguments passed to the parent CharField.
    """

    def __init__(
        self, *args: tuple, min_length: int = BaseCharLenghts.CHAR_LEN_3, **kwargs: dict
    ):
        """
        Initialize the instance with additional parameters and validators.

        This constructor initializes the instance with the given arguments, applies
        specific settings, and extends the validators to enforce minimum length and
        disallow unwanted characters.

        Parameters:
        args: tuple
            Positional arguments to be passed to the superclass initializer.
        min_length: int, optional
            Minimum length that the field value must meet. Default is the value from
            BaseCharLenghts.CHAR_LEN_3.
        kwargs: dict
            Keyword arguments to be passed to the superclass initializer.

        """
        kwargs["max_length"] = BaseCharLenghts.CHAR_LEN_50
        kwargs["error_messages"] = {
            "blank": "This field is required.",
            "max_length": "Must be maximum 50 Characters.",
            "min_length": "Must be minimum 3 Characters.",
        }
        super().__init__(*args, **kwargs)
        self.validators.extend(
            [MinLengthValidator(min_length), ValidateUnwantedCharacters(("/",))]
        )
