"""This module provides a class to find PII regex matches in a given text."""
from typing import Dict, Pattern

from . import regexes as all_regexes

REGEXS_MAP: Dict[str, Pattern] = {
    "phone": all_regexes.PHONE_REGEX,
    "phone_with_exts": all_regexes.PHONE_EXT_REGEX,
    "emails": all_regexes.EMAIL_REGEX,
    "credit_cards": all_regexes.CREDIT_CARD_REGEX,
    "zip_code": all_regexes.ZIP_CODE_REGEX,
}


class PIIRegex:
    """
    A class that contains a static method to get PII regex matches.
    """

    @staticmethod
    def get_matches(text: str) -> Dict[str, list]:
        """
        Find all PII regex matches in the given text.

        Args:
            text (str): The text to search for PII regex matches.

        Returns:
            Dict[str, list]: A dictionary where the keys are the PII regex types
                and the values are lists of matches (if any).
        """
        results = {}
        if text:
            for k, regex in REGEXS_MAP.items():
                regex_result = [x for x in regex.findall(text)]
                results[k] = regex_result
        return results
