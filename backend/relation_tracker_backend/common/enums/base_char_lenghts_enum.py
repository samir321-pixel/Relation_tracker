"""This module defines the `BaseCharLenghts` enumeration for character lengths."""
from enum import IntEnum
from typing import Literal


class BaseCharLenghts(IntEnum):
    """An enumeration of character lengths."""

    CHAR_LEN_2: Literal[2] = 2
    CHAR_LEN_3: Literal[3] = 3
    CHAR_LEN_5: Literal[5] = 5
    CHAR_LEN_10: Literal[10] = 10
    CHAR_LEN_14: Literal[14] = 14
    CHAR_LEN_18: Literal[18] = 18
    CHAR_LEN_20: Literal[20] = 20
    CHAR_LEN_25: Literal[25] = 25
    CHAR_LEN_32: Literal[32] = 32
    CHAR_LEN_35: Literal[35] = 35
    CHAR_LEN_36: Literal[36] = 36
    CHAR_LEN_40: Literal[40] = 40
    CHAR_LEN_50: Literal[50] = 50
    CHAR_LEN_75: Literal[75] = 75
    CHAR_LEN_100: Literal[100] = 100
    CHAR_LEN_150: Literal[150] = 150
    CHAR_LEN_200: Literal[200] = 200
    CHAR_LEN_250: Literal[250] = 250
    CHAR_LEN_1000: Literal[1000] = 1000
