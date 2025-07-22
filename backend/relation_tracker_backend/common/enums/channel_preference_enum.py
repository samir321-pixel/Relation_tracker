"""
Define enumeration for channel preferences.

This module defines the `ChannelPreferenceEnum` class used for managing
and categorizing features based on preferences for enabling or disabling
functionalities.
"""
from enum import Enum


class ChannelPreferenceEnum(Enum):
    """
    Define enumeration for channel preferences.

    This Enum is used for managing different channel preferences. It allows
    categorization of features based on certain preferences like enabling
    or disabling functionalities as per the enumerated choice.
    """

    # Feature Enable disable will be depend on this
    FEATURE_GOLD = ("feature_gold",)
