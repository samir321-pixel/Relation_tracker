"""This module provides a processor to scrub Personally Identifiable Information (PII) from log events."""
import logging
from copy import deepcopy

from structlog.typing import EventDict

from ..pii_scrubber import PIIScrubber


class PIILogScrubber:
    """A class to scrub Personally Identifiable Information (PII) from log events."""

    @classmethod
    def scrub(
        cls: "PIILogScrubber",
        logger: logging.Logger,
        name: str,
        event_dict: "EventDict",
    ) -> "EventDict":
        """
        Scrub the given event dictionary.

        Args:
            logger: The logger instance.
            name: The logger name.
            event_dict: The event dictionary to scrub.

        Returns:
            The scrubbed event dictionary.
        """
        result = PIIScrubber.scrub_node(None, deepcopy(event_dict))
        return result
