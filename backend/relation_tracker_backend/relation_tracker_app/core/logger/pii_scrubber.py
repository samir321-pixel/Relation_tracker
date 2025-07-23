"""This module provides a class to scrub sensitive information from log records."""
from dataclasses import asdict, is_dataclass
from typing import Callable, Dict, List, Optional

from .pii_regex import PIIRegex


class PIIScrubber:
    """This class provides methods to scrub sensitive information from log records."""

    EMAIL_KEYS_TO_SCRUB: list[str] = ["email", "email_address"]
    PHONE_KEYS_TO_SCRUB: list[str] = ["phone", "mobile_phone", "mobile_phone_number"]
    IGNORE_KEYS_TO_SCRUB: list[str] = ["event", "level", "code", "error_code"]

    @classmethod
    def __get_scrub_key_function_map(cls) -> dict[str, callable]:
        """
        Get a mapping of keys to their corresponding scrub functions.

        Returns:
            dict[str, callable]: A dictionary where keys are data types as strings
            and values are functions to scrub the corresponding data type.
        """
        """
        Get a mapping of keys to their corresponding scrub functions.

        Returns:
            dict[str, callable]: A dictionary where keys are data types as strings
            and values are functions to scrub the corresponding data type.
        """
        return {
            "username": PIIScrubber.scrub_email_address,
            "name": PIIScrubber.scrub_name,
            "full_name": PIIScrubber.scrub_name,
            "first_name": PIIScrubber.scrub_name,
            "last_name": PIIScrubber.scrub_name,
            "ssn": PIIScrubber.scrub_string,
            "address": PIIScrubber.scrub_name,
            "api": PIIScrubber.scrub_string,
            "key": PIIScrubber.scrub_string,
            "password": PIIScrubber.scrub_password,
        }

    @classmethod
    def __get_regex_key_with_scrub_fun_map(cls) -> Dict[str, Callable[[str], str]]:
        """
        Get a mapping of regex types to their corresponding scrub functions.

        Returns:
            dict[str, callable[[str], str]]: A dictionary where keys are regex types
            and values are functions to scrub the corresponding data type.
        """
        return {
            "phone": PIIScrubber.scrub_phone,
            "phone_with_exts": PIIScrubber.scrub_phone,
            "emails": PIIScrubber.scrub_email_address,
            "credit_cards": PIIScrubber.scrub_credit_card,
            # "zip_code": PIIScrubber.scrub_zip_code, # TODO: This does not exists
        }

    @staticmethod
    def scrub_string(value: str) -> str:
        """
        Scrubs a string by replacing the middle section with asterisks.

        Args:
            value (str): The string to scrub.

        Returns:
            str: The scrubbed string.
        """
        length = len(value)
        scrub_length = int(0.8 * length / 2)
        start_index = (length - scrub_length) // 2
        end_index = start_index + scrub_length
        scrubbed_substring = "*" * scrub_length
        return value[:start_index] + scrubbed_substring + value[end_index:]

    @staticmethod
    def scrub_email_address(dirty_email: str) -> str:
        """
        Scrubs an email address by replacing the local part with asterisks.

        Args:
            dirty_email (str): The email address to scrub.

        Returns:
            str: The scrubbed email address.
        """
        if not dirty_email:
            return ""
        user: str
        at_sign: str
        domain: str
        user, at_sign, domain = dirty_email.partition("@")

        if not at_sign:
            # Dosent contain an @ sign so return it scrubbed
            return f"{PIIScrubber.scrub_name(dirty_email)}"

        if not user:
            # Make into "@s********"
            return f"@{PIIScrubber.scrub_name(domain)}"

    @staticmethod
    def scrub_name(dirty_string: str, filler: str = "*") -> str:
        """
        Scrubs a string by replacing all characters except the first one of each word with asterisks.

        Args:
            dirty_string (str): The string to scrub.
            filler (str): The character used to replace the string characters.

        Returns:
            str: A string with all characters except the first one of each word replaced by the filler character.
        """
        if not dirty_string:
            return ""

        dirty_words = dirty_string.strip().split(" ")

        return " ".join(
            [
                f"{word[0]}{filler * (len(word) - 1)}"
                for word in dirty_words
                if word.strip()
            ]
        )

    @staticmethod
    def scrub_password(dirty_pw: str, filler: str = "*") -> str:
        """
        Scrubs a password by replacing it with asterisks.

        Args:
            dirty_pw (str): The original password to be scrubbed.
            filler (str): The character used to replace the password characters.

        Returns:
            str: A string with the password replaced by the filler character.
        """
        return f"{filler * 8}"

    @staticmethod
    def scrub_phone(dirty_phone: str, filler: str = "*") -> str:
        """
        Scrubs a phone number by replacing digits with asterisks, keeping the last two digits visible.

        Args:
            dirty_phone (str): The original phone number to be scrubbed.
            filler (str): The character used to replace the phone number digits.

        Returns:
            str: A string with the phone number replaced by the filler character, except for the last two digits.
        """
        return f"{filler * (len(dirty_phone) - 2)}{dirty_phone[-2:]}"

    @staticmethod
    def scrub_credit_card(value: str) -> str:
        """
        Scrubs a credit card number by replacing digits with asterisks, keeping the first 6 and last 4 digits visible.

        Args:
            value (str): The original credit card number to be scrubbed.

        Returns:
            str: A string with the credit card number replaced by asterisks, except for the first 6 and last 4 digits.
        """
        sep_space = " "
        sep_dash = "-"
        if sep_space in value or sep_dash in value:
            seperator = sep_dash if sep_dash in value else sep_space
            split_values = value.split(seperator)
            if len(split_values) != 4:
                return value
            split_values[1] = f"{split_values[1][:2]}XX"
            split_values[2] = "XXXX"
            return seperator.join(split_values)
        elif len(value) in [15, 16]:
            return f"{value[:6]}XXXXXX{value[11:len(value)]}"
        return PIIScrubber.scrub_string(value)

    @classmethod
    def __check_key_by_containing_words(
        cls: "PIIScrubber", scrub_key: Optional[str], node: str
    ) -> str:
        """
        Check the scrub key and applies the appropriate scrubbing function to the node.

        Args:
            scrub_key (Optional[str]): The key to determine the scrubbing method.
            node (str): The data to be scrubbed.

        Returns:
            str: The scrubbed data if a matching key is found, otherwise the original node.
        """
        if not scrub_key:
            return node

        if any(email_key in scrub_key for email_key in cls.EMAIL_KEYS_TO_SCRUB):
            return PIIScrubber.scrub_email_address(node)
        elif any(phone_key in scrub_key for phone_key in cls.PHONE_KEYS_TO_SCRUB):
            return PIIScrubber.scrub_phone(node)
        elif scrub_key in cls.__get_scrub_key_function_map():
            return cls.__get_scrub_key_function_map()[scrub_key](node)
        else:
            return node

    @classmethod
    def _traverse_and_replace_substrings(
        cls, node: str, replace_substrings: List[str], matching_key: str
    ) -> str:
        """
        Traverse the given string node and replace all occurrences of the given substrings with their scrubbed values.

        Args:
            node (str): The string in which to replace the substrings.
            replace_substrings (List[str]): A list of substrings to replace.
            matching_key (str): The key that determines which scrubbing function to use.

        Returns:
            str: The modified string with the substrings replaced.
        """
        # Iterate over the list of substrings to replace
        for substring in replace_substrings:
            # Get the scrubbed value of the substring
            scrubbed_string = cls.__get_regex_key_with_scrub_fun_map()[matching_key](
                substring
            )
            # Replace the first occurrence of the substring in the node with its scrubbed value
            node = node.replace(substring, scrubbed_string, 1)
        return node

    @classmethod
    def _check_value_using_regex(cls: "PIIScrubber", node: str) -> str:
        """
        Check the node for PII using regex and scrub the detected values.

        Args:
            node (str): The string to be checked for PII.

        Returns:
            str: The modified string with PII values scrubbed.
        """
        matches: Dict[str, List[str]] = PIIRegex.get_matches(text=node)
        matches = dict(sorted(matches.items()))
        for match_key, match_values in matches.items():
            if match_key in cls.__get_regex_key_with_scrub_fun_map().keys():
                node = cls._traverse_and_replace_substrings(
                    node=node, replace_substrings=match_values, matching_key=match_key
                )
        return node

    @classmethod
    def _traverse_string_node(cls: "PIIScrubber", scrub_key: str, node: str) -> str:
        """
        Traverse the string node and apply scrubbing based on the scrub key.

        Args:
            scrub_key (str): The key used to determine the scrubbing method.
            node (str): The string to traverse and scrub.

        Returns:
            str: The scrubbed string.
        """
        if scrub_key in cls.IGNORE_KEYS_TO_SCRUB:
            return node
        node = cls.__check_key_by_containing_words(scrub_key=scrub_key, node=node)
        node = cls._check_value_using_regex(node=node)
        return node

    @classmethod
    def scrub_node(cls: "PIIScrubber", scrub_key: Optional[str], node: any) -> any:
        """
        Scrub sensitive information from the node based on its type.

        Args:
            scrub_key (Optional[str]): The key used to determine the scrubbing method.
            node (any): The data structure to be scrubbed which can be a dictionary, list, set, tuple, dataclass, or string.

        Returns:
            any: The scrubbed data structure with sensitive information removed.
        """
        if isinstance(node, dict):
            for key in node:
                node[key] = cls.scrub_node(key, node[key])
            return node
        elif isinstance(node, list):
            return [cls.scrub_node(None, item) for item in node]
        elif isinstance(node, set):
            return set(cls.scrub_node(None, item) for item in node)
        elif isinstance(node, tuple):
            return tuple(cls.scrub_node(None, item) for item in node)
        elif is_dataclass(node):
            data_in_dict = asdict(node)
            return cls.scrub_node(None, data_in_dict)
        elif isinstance(node, str):
            return cls._traverse_string_node(scrub_key=scrub_key, node=node)
        return node
