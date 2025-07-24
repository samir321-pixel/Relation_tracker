"""
Provide a singleton implementation for a Redis-based cache system.

This module includes a class that interfaces with a Redis backend to perform caching
operations such as storing, retrieving, and deleting data. It ensures a singleton
pattern to maintain a single active Redis client connection.

"""
import json
from typing import Dict, List, Tuple, Union

from common.caching import BaseCache
from django.core.cache import caches


class RedisCache(BaseCache):
    """
    Provide a singleton implementation for a Redis-based cache system.

    This class is designed to interface with a Redis backend to provide caching
    functionality. It facilitates operations such as storing, retrieving, and deleting
    various data types in the form of strings, JSON objects, or serialized data. The
    class ensures that only one instance of the cache is created (singleton), providing
    a consistent Redis client connection for all operations.

    Attributes:
        redis_client: The underlying Redis client used to perform operations.
    """

    _instance = None
    redis_client = None
    _expiry = None

    def __new__(cls, expiry: int = None, *args: Tuple, **kwargs: Dict) -> "RedisCache":
        """
        Create a new instance of RedisCache class, ensuring it's a singleton.

        This method initializes a RedisCache instance and ensures that only one
        instance of the class exists. It handles the creation and retrieval of the
        underlying Redis client to maintain a consistent connection. Additionally,
        it allows setting a default expiry time for cached items.

        Parameters:
            cls: The class itself.
            expiry: Optional; specifies the default expiration time for cache keys
                when not explicitly set (in seconds).
            *args: Additional positional arguments passed to the parent class.
            **kwargs: Additional keyword arguments passed to the parent class.

        Returns:
            RedisCache: A new or existing instance of RedisCache.
        """
        if not cls._instance:
            cls._instance = super().__new__(cls, *args, **kwargs)
            cls._instance.redis_client = caches["default"].client.get_client()
            cls._instance._expiry = expiry
        else:
            cls.redis_client = cls._instance.redis_client
        cls._expiry = expiry
        return cls._instance

    def get(self, key: str) -> Union[str, dict, int, float, list]:
        """
        Retrieve the value associated with a given key from the Redis database.

        Decodes the value if it is in bytes format, and attempts to parse it as a
        JSON-encoded string. If the value is not JSON-encoded, it directly returns the
        decoded or original value.

        Args:
            key: A string representing the key to fetch the value for.

        Returns:
            Union[str, dict, int, float, list]: The value associated with the given key.
            If the value is JSON-encoded, the parsed object is returned. Otherwise,
            the decoded or raw value is returned.

        Raises:
            json.decoder.JSONDecodeError: If the value is not a valid JSON-encoded
            string during parsing.
        """
        value = self.redis_client.get(key)
        if value is not None:
            if isinstance(value, bytes):
                value = value.decode("utf-8")
            try:
                return json.loads(value)
            except json.decoder.JSONDecodeError:
                return value

    def set(
        self, key: str, value: Union[str, dict, int, float, list], expiry: int = None
    ) -> None:
        """
        Set a key-value pair in the Redis cache with optional expiration.

        Validates and formats the value if it is not a string before storing it
        in the cache. Provides functionality to specify an expiration time for
        the stored value in seconds.

        Parameters:
        key: str
            The key for the cache entry to be stored.
        value: Union[str, dict, int, float, list]
            The value to associate with the specified key in the cache. Non-string
            types will be converted to a JSON-encoded string.
        expiry: int, optional
            The expiration time for the cache entry in seconds. Defaults to a
            predefined expiration value if not provided.

        Returns:
        None
        """
        if not isinstance(value, str):
            value = json.dumps(value)
        self.redis_client.set(key, value, ex=expiry or self._expiry)

    def delete(self, key: str) -> int:
        """
        Delete a key from the Redis database.

        Removes the specified key from the Redis database that the Redis client is
        connected to.

        Args:
        key: The key to delete from the Redis database.

        Returns:
        The number of keys that were removed (typically 0 if the key did not exist,
        or 1 if the key was successfully deleted).

        Raises:
        RedisError: If an issue occurs while attempting to delete the key.
        """
        return self.redis_client.delete(key)

    def delete_many(self, keys: List[str | bytes]) -> int:
        """
        Delete multiple keys from the Redis database.

        This method deletes a list of keys from the Redis database. Each key can be
        either a string or bytes, and it ensures multiple keys are removed in a
        single operation.

        Parameters:
        keys: List[str | bytes]
            A list of keys, either as strings or bytes, to be deleted from the Redis
            database. Proper validation should be done before passing keys to avoid
            unwanted characters.

        Returns:
        int
            The number of keys that were successfully deleted from the Redis
            database.
        """
        return self.redis_client.delete(*keys)

    def delete_all(self) -> int:
        """
        Delete all keys from the cache and return the count of deleted keys.

        This method interacts with the Redis client to retrieve all keys in the
        cache and deletes them. It returns the number of keys that were deleted.

        Returns
        -------
        int
            The total number of keys deleted from the Redis cache.
        """
        cache_keys = self.redis_client.keys()
        if cache_keys:
            return self.redis_client.delete(*cache_keys)

    def keys(self) -> List[bytes | str]:
        """
        Retrieve all keys from the Redis database.

        This method fetches all keys stored in the Redis database that match the
        pattern defined during client initialization or based on current configurations.

        Returns:
            List[bytes | str]: A list of keys found in the Redis database, each key
            as either a byte string or a plain string.
        """
        return self.redis_client.keys()
