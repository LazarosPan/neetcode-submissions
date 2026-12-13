from collections import defaultdict, OrderedDict


class LFUCache:
    """
    Least Frequently Used (LFU) Cache with LRU tie-breaking.

    Data structures:
        capacity: Maximum number of cached keys.
        cache: Maps key -> (value, frequency).
        freq_map: Maps frequency -> OrderedDict of keys.
        min_freq: Minimum frequency currently in the cache.

    OrderedDict maintains insertion/access order:
        - First key: Least Recently Used (LRU).
        - Last key: Most Recently Used (MRU).

    Time Complexity:
        get(): O(1) average
        put(): O(1) average

    Space Complexity:
        O(capacity)
    """

    def __init__(self, capacity: int):
        """Initialize an empty LFU cache with the given capacity."""

        self.capacity = capacity

        # Maps each key to its (value, frequency).
        self.cache = {}

        # Groups keys by frequency while preserving LRU order.
        self.freq_map = defaultdict(OrderedDict)

        # Tracks the smallest frequency among cached keys.
        self.min_freq = 0

    def _update_freq(self, key: int) -> None:
        """Increase a key's frequency and update its recency."""

        value, freq = self.cache[key]

        # Remove the key from its current frequency group.
        del self.freq_map[freq][key]

        # If the minimum-frequency group becomes empty,
        # the minimum frequency increases by exactly one.
        if freq == self.min_freq and not self.freq_map[freq]:
            self.min_freq += 1

        # Increment the key's access frequency.
        new_freq = freq + 1

        # Update the key's frequency in the cache.
        self.cache[key] = (value, new_freq)

        # Insert at the end of the new frequency group (MRU).
        self.freq_map[new_freq][key] = None

    def get(self, key: int) -> int:
        """
        Return the value associated with key, or -1 if absent.

        A successful lookup increments the key's frequency
        and marks it as most recently used within its new group.

        Time Complexity: O(1) average.
        """

        # Return -1 if the key does not exist.
        if key not in self.cache:
            return -1

        # Retrieve the value before updating its frequency.
        value = self.cache[key][0]

        # Successful access increases frequency by one.
        self._update_freq(key)

        return value

    def put(self, key: int, value: int) -> None:
        """
        Insert a new key or update an existing key.

        Existing key:
            Update its value and increment its frequency.

        New key:
            Evict the LFU key if the cache is full.
            Break frequency ties using LRU order.
            Insert the new key with frequency 1.

        Time Complexity: O(1) average.
        """

        # A zero-capacity cache cannot store anything.
        if self.capacity == 0:
            return

        # Case 1: Key already exists.
        if key in self.cache:

            # Update the stored value.
            _, freq = self.cache[key]
            self.cache[key] = (value, freq)

            # Updating an existing key counts as an access.
            self._update_freq(key)
            return

        # Case 2: Key is new and the cache is full.
        if len(self.cache) >= self.capacity:

            # Remove the LRU key from the minimum-frequency group.
            lru_key, _ = self.freq_map[self.min_freq].popitem(
                last=False
            )

            # Remove the evicted key from the main cache.
            del self.cache[lru_key]

        # Insert the new key with initial frequency 1.
        self.cache[key] = (value, 1)

        # Append it as the MRU key in frequency group 1.
        self.freq_map[1][key] = None

        # A newly inserted key always has frequency 1.
        self.min_freq = 1