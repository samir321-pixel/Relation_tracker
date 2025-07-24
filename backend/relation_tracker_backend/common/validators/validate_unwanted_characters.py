"""Handle validation of unwanted characters in input strings."""
from django.utils.deconstruct import deconstructible


@deconstructible
class ValidateUnwantedCharacters:
    """
    Enable validation for unwanted characters in a given input.

    This class is designed to handle unwanted characters provided at initialization.
    It allows validation and identification of these characters when invoked. This
    is typically used to sanitize inputs or check for invalid characters.

    Attributes:
        unwanted_characters: tuple
            A tuple containing the unwanted characters to be used for validation.
    """

    def __init__(self, unwanted_characters: tuple):
        """
        Initialize an instance of the class with unwanted characters.

        The class is designed to handle or process unwanted characters provided
        during initialization. These unwanted characters can then be accessed
        or used in the class's methods as needed.

        Parameters:
            unwanted_characters: tuple
                A tuple containing unwanted characters.

        Attributes:
            unwanted_characters: tuple
                Stores unwanted characters specified at the time of object initialization.
        """
        self.unwanted_characters = unwanted_characters

    def __call__(self, value: str):
        """
        Invoke the object with a given value, validating and processing it.

        This method checks for the first non-None value within the unwanted_characters
        attribute, which represents unwanted characters that need to be identified.
        The method does not make use of the input value directly and simply focuses
        on parsing the unwanted_characters attribute.

        Returns the first unwanted character found in the unwanted_characters
        attribute or None if none are found.

        Parameters:
            value: str
                The input string to process.

        Returns:
            str | None
                The first unwanted character found or None if no such character exists.
        """
        unwanted_characters = next(
            (
                unwanted_character
                for unwanted_character in self.unwanted_characters
                if unwanted_character is not None
            ),
        )
        return unwanted_characters
