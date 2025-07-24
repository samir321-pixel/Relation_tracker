"""
Module for an abstract cache interface.

This module defines a BaseCache class, which provides method signatures
for core cache operations. These include retrieving, setting, deleting,
and listing keys and values from a storage mechanism. The actual
implementation for each method must be provided by subclasses.

Proper input validation and error handling are expected in the implementations of
this base class. This module does not provide any working logic or behavior
for cache storage and manipulation.
"""
from typing import List, Union


class BaseCache:
    """
    BaseCache provides an abstract interface for cache operations.

    This class defines method signatures and expected behaviors for basic cache
    operations such as retrieving, storing, deleting, and listing cached values.
    It can be extended or implemented to provide specific caching mechanisms using
    an underlying data store. Input validation and appropriate error handling must
    be implemented in derived classes.
    """

    def get(self, key: str) -> Union[str, dict, int, float, list]:
        """
        Retrieve the value associated with the specified key from the data source.

        This method attempts to retrieve a value associated with a given key.
        The returned value can be of various types, such as string, dictionary,
        integer, float, or list. If the key is not found or retrieval is not
        possible, it may raise a NotImplementedError (indicating no actual
        implementation). Input validation is performed to ensure that the key
        is a proper string, free of unwanted characters.

        Args:
            key (str): The identifier used to retrieve the corresponding value.
                Must be a valid string free of any unwanted or invalid characters.

        Raises:
            NotImplementedError: This function currently acts as a placeholder
                and does not implement any actual logic.

        Returns:
            Union[str, dict, int, float, list]: The value associated with the key,
                if implementation exists and the retrieval succeeds.
        """
        raise NotImplementedError()

    def set(
        self, key: str, value: Union[str, dict, int, float, list], expiry: int = None
    ) -> None:
        """
        Set a value in the storage with an optional expiry time.

        This method sets a value associated with a given key into the storage. The
        value can be of various supported types, including strings, dictionaries,
        integers, floats, and lists. Additionally, an optional expiry time can
        be provided to automatically remove the key-value pair after a specified
        duration.

        Parameters:
        key (str): The key under which the value is to be stored. Must be a string.

        value (Union[str, dict, int, float, list]): The value to be stored, which can
        be of type string, dictionary, integer, float, or list.

        expiry (int, optional): The expiry time in seconds after which the stored
        value will be automatically removed. Default is None, meaning the value
        will not expire.

        Raises:
        NotImplementedError: Raised when the method is not implemented.
        """
        raise NotImplementedError()

    def delete(self, key: str) -> int:
        """
        Delete a specified key and return the removal status.

        Raise an error as this method is not implemented.

        Parameters:
        key (str): The key to be deleted.

        Returns:
        int: Placeholder return type. No actual functionality implemented.

        Raises:
        NotImplementedError: Always raised, as the method has not been implemented.
        """
        raise NotImplementedError()

    def delete_many(self, keys: List[str]) -> int:
        """
        Delete multiple keys from the data store.

        This method takes a list of keys and removes them from the data store.
        Users must ensure that the provided keys do not contain any
        unwanted characters, as those could cause validation to fail.

        Parameters:
        keys: List[str]
            A list of keys to be deleted from the data store.

        Returns:
        int
            The number of keys successfully deleted.

        Raises:
        NotImplementedError
            This method is not implemented in the base class and should be
            overridden in a subclass.
        """
        raise NotImplementedError()

    def delete_all(self) -> int:
        """
        Delete all items from the collection.

        This method serves as a placeholder for deleting all items within a certain
        collection or data structure. It raises a NotImplementedError, signaling that
        subclasses are responsible for implementing this functionality.

        Raises:
            NotImplementedError: This method is intended to be implemented in a
            subclass and is not operational in its base form.

        Returns:
            int: The number of items deleted, once implemented.
        """
        raise NotImplementedError()

    def keys(self) -> List[str]:
        """
        Return a list of all keys in the collection.

        This method is an abstract method and needs to be implemented in subclasses.
        It should provide a list of all keys present in the collection.

        Raises:
            NotImplementedError: If the method is not implemented in a subclass.

        Returns:
            List[str]: A list of all keys as strings.
        """
        raise NotImplementedError()
