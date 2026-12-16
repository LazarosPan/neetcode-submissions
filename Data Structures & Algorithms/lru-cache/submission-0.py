class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity

        # Hash map: key -> Node (O(1) average lookup)
        self.cache = {}

        # Dummy nodes simplify insertion and deletion
        self.head = Node()
        self.tail = Node()

        # Initially, the doubly linked list is empty
        self.head.next = self.tail
        self.tail.prev = self.head

        # Order: HEAD <-> LRU ... MRU <-> TAIL

    def _remove(self, node):
        # Remove a node from its current position in O(1)
        prev_node = node.prev
        next_node = node.next

        # Connect neighboring nodes, bypassing the removed node
        prev_node.next = next_node
        next_node.prev = prev_node

    def _insert(self, node):
        # Insert node immediately before tail (MRU position)
        prev_node = self.tail.prev

        # Connect the previous MRU to the new node
        prev_node.next = node
        node.prev = prev_node

        # Connect the new node to tail
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        # Return -1 if the key does not exist
        if key not in self.cache:
            return -1

        # Retrieve the node in O(1) average time
        node = self.cache[key]

        # Accessing a key makes it the most recently used
        self._remove(node)
        self._insert(node)

        # Return the stored value
        return node.value

    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            # Key exists: retrieve its node
            node = self.cache[key]

            # Update its value
            node.value = value

            # Remove it from its current position
            self._remove(node)

            # Move it to the MRU position
            self._insert(node)

        else:
            # Key does not exist: create a new node
            node = Node(key, value)

            # Store the node in the hash map
            self.cache[key] = node

            # Insert the new node at the MRU position
            self._insert(node)

            # If capacity is exceeded, evict the LRU node
            if len(self.cache) > self.capacity:

                # LRU is always immediately after head
                lru = self.head.next

                # Remove the LRU node from the linked list
                self._remove(lru)

                # Remove its key from the hash map
                del self.cache[lru.key]