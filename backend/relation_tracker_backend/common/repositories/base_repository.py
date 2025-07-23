"""This module defines the `BaseRepository` for managing common CRUD operations."""
import uuid
from typing import Any, Dict, Generic, List, Optional, Tuple, Type, TypeVar

from common.enums import LoggingLevelEnum
from common.logger import BaseLogger

# from django.conf import settings
from django.db.models import Model, QuerySet

T = TypeVar("T", bound=Model)


class BaseRepository(Generic[T]):
    """
    A generic repository class that abstracts common CRUD operations for Django ORM models.

    Args:
        model (Type[T]): The Django model class to be used with the repository.
    """

    def __init__(self, model: Type[T]) -> None:
        """
        Initialize the repository with the given model.

        Args:
            model (Type[T]): The Django model class.
        """
        self.model = model
        self.manager = model.objects
        self.logger = BaseLogger(instance=self)

    def create(
        self,
        data: Dict[str, Any],
        created_by: Optional[Model] = None,
        actor: Optional[Model] = None,
        skip_signals: bool = False,
    ) -> T:
        """
        Create and saves a new instance of the model with the provided data.

        Args:
            data (Dict[str, Any]): Fields and values for the new instance.
            created_by (Optional[Model]): User or entity creating the instance.
            actor (Optional[Model]): Actor performing the operation.
            skip_signals (bool): Whether to skip Django signals during save.

        Returns:
            T: The created model instance.
        """
        instance = self.model(**data)
        try:
            if hasattr(instance, "created_by") and created_by:
                instance.created_by = created_by
            if hasattr(instance, "actor") and created_by:
                instance.actor = actor
            if skip_signals:
                instance.skip_signals = skip_signals
            instance.save()
        except Exception as e:
            self.logger.log_function_entry(
                log_text=str(e), logger_type=LoggingLevelEnum.DEBUG
            )
        return instance

    def get_by_id(
        self,
        obj_id: uuid.UUID | str,
        select_related_fields: Optional[List[str]] = None,
        prefetch_related_fields: Optional[List[str]] = None,
    ) -> T:
        """
        Retrieve a single instance by its primary key.

        Args:
            obj_id (uuid.UUID | str): The primary key of the instance.
            select_related_fields (Optional[List[str]]): Related fields to select.
            prefetch_related_fields (Optional[List[str]]): Related fields to prefetch.

        Returns:
            T: The requested model instance.
        """
        queryset = self.model.objects
        if select_related_fields:
            queryset = queryset.select_related(*select_related_fields)
        if prefetch_related_fields:
            queryset = queryset.prefetch_related(*prefetch_related_fields)
        return queryset.get(id=obj_id)

    def get_all(self, filters: Dict[str, Any]) -> QuerySet[T]:
        """
        Retrieve all instances that match the given filters.

        Args:
            filters (Dict[str, Any]): Field-value pairs to filter by.

        Returns:
            QuerySet[T]: A queryset of matching model instances.
        """
        queryset = self.manager.filter(**filters)
        return queryset

    def exists(self, filters: Dict[str, Any]) -> bool:
        """
        Check whether any instances match the given filters.

        Args:
            filters (Dict[str, Any]): Field-value pairs to filter by.

        Returns:
            bool: True if any matching instance exists, False otherwise.
        """
        return self.get_all(filters).exists()

    def update(
        self,
        obj_id: uuid.UUID | str,
        data: Dict[str, Any],
        updated_by: Optional[Model] = None,
    ) -> Optional[T]:
        """
        Update an instance with the given ID using the provided data.

        Args:
            obj_id (uuid.UUID | str): The ID of the instance to update.
            data (Dict[str, Any]): The fields and values to update.
            updated_by (Optional[Model]): The user performing the update.

        Returns:
            Optional[T]: The updated instance, or None if not found.
        """
        try:
            instance = self.get_by_id(obj_id)
        except self.model.DoesNotExist:
            return None

        for key, value in data.items():
            setattr(instance, key, value)

        if hasattr(instance, "last_updated_by") and updated_by:
            instance.last_updated_by = updated_by

        instance.save()
        return instance

    def update_all(self, filters: Dict[str, Any], update_data: Dict[str, Any]) -> int:
        """
        Bulk updates all records that match the given filters.

        Args:
            filters (Dict[str, Any]): Conditions for selecting records.
            update_data (Dict[str, Any]): Fields and values to update.

        Returns:
            int: Number of records updated.
        """
        queryset = self.manager.filter(**filters)
        updated_count = queryset.update(**update_data)
        return updated_count

    def update_or_create(
        self, data: Dict[str, Any], defaults: Optional[Dict[str, Any]] = None
    ) -> Tuple[T, bool]:
        """
        Update an existing record or creates a new one if it does not exist.

        Args:
            data (Dict[str, Any]): Fields to find the record.
            defaults (Optional[Dict[str, Any]]): Fields to update or create with.

        Returns:
            Tuple[T, bool]: The model instance and a boolean indicating creation.
        """
        instance, created = self.manager.update_or_create(**data, defaults=defaults)
        return instance, created

    def delete(self, obj_id: uuid.UUID | str) -> bool:
        """
        Delete the instance with the given ID.

        Args:
            obj_id (uuid.UUID | str): The primary key of the instance to delete.

        Returns:
            bool: True if the instance was deleted, False if not found.
        """
        try:
            instance = self.get_by_id(obj_id)
            instance.delete()
            return True
        except self.model.DoesNotExist:
            return False

    def get_or_create(
        self, defaults: Optional[Dict[str, Any]] = None, **lookup: Any
    ) -> Tuple[T, bool]:
        """
        Retrieve an existing instance or creates a new one.

        Args:
            defaults (Optional[Dict[str, Any]]): Default values for creation.
            **lookup (Any): Fields used to find the instance.

        Returns:
            Tuple[T, bool]: The instance and a boolean indicating creation.
        """
        instance, created = self.manager.get_or_create(defaults=defaults, **lookup)

        if created:
            self.logger.log_function_entry(
                f"Created new {self.model.__name__} instance with ID: {instance.id}"
            )
        else:
            self.logger.log_function_entry(
                f"Retrieved existing {self.model.__name__} instance with ID: {instance.id}"
            )

        return instance, created

    def bulk_create(self, instances: List[T]) -> None:
        """
        Create multiple instances in bulk.

        Args:
            instances (List[T]): List of model instances to create.
        """
        self.logger.log_function_entry(
            f"Bulk creating {self.model.__name__} instances."
        )
        self.manager.bulk_create(
            instances,
            batch_size=10,  # TODO: set bulk size in settings.BULK_CREATE_BATCH_SIZE
        )
        self.logger.log_function_entry(
            f"Bulk created {self.model.__name__} instances, count: {len(instances)}"
        )

    def bulk_update(self, instances: List[T], fields: List[str]) -> None:
        """
        Update multiple instances in bulk.

        Args:
            instances (List[T]): List of model instances to update.
            fields (List[str]): Fields to update.

        Returns:
            None
        """
        self.logger.log_function_entry(
            f"Bulk updating {self.model.__name__} instances."
        )
        self.manager.bulk_update(
            objs=instances,
            fields=fields,
            batch_size=10,  # TODO: set bulk update size in settings.BULK_UPDATE_BATCH_SIZE
        )
