"""This module defines the `ActivityStatusEnum` class for managing activity statuses."""
from enum import Enum
from typing import List, Tuple


class ActivityStatusEnum(str, Enum):
    """Represents the status of an activity."""

    PENDING: str = "pending"
    IN_PROGRESS: str = "in_progress"
    MIGRATE_IN_PROGRESS: str = "migrate_in_progress"
    SUCCESS: str = "success"
    FAILED: str = "failed"
    CANCELLED: str = "cancelled"

    @classmethod
    def choices(cls) -> List[Tuple[str, str]]:
        """Return a list of tuples containing the status value and its label."""
        return [(status.value, status.label()) for status in cls]

    def label(self) -> str:
        """Return the label for the current status."""
        labels: dict[str, str] = {
            self.PENDING: "Pending",
            self.IN_PROGRESS: "In Progress",
            self.MIGRATE_IN_PROGRESS: "Migrate In Progress",
            self.SUCCESS: "Success",
            self.FAILED: "Failed",
            self.CANCELLED: "Cancelled",
        }
        return labels[self]
