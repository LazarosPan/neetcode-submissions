class MyCircularQueue:
    """Fixed-size circular queue using an array."""

    def __init__(self, k: int):
        """Initialize a queue with capacity k."""
        self.queue = [0] * k
        self.k = k
        self.front = 0
        self.count = 0

    def enQueue(self, value: int) -> bool:
        """Insert a value at the rear of the queue."""
        if self.isFull():
            return False

        # Calculate the next available index, wrapping around if needed
        rear = (self.front + self.count) % self.k
        self.queue[rear] = value
        self.count += 1

        return True

    def deQueue(self) -> bool:
        """Remove the front element from the queue."""
        if self.isEmpty():
            return False

        # Move front forward, wrapping around at the end
        self.front = (self.front + 1) % self.k
        self.count -= 1

        return True

    def Front(self) -> int:
        """Return the front element, or -1 if empty."""
        if self.isEmpty():
            return -1

        return self.queue[self.front]

    def Rear(self) -> int:
        """Return the rear element, or -1 if empty."""
        if self.isEmpty():
            return -1

        # Find the last occupied index, wrapping around if needed
        rear = (self.front + self.count - 1) % self.k
        return self.queue[rear]

    def isEmpty(self) -> bool:
        """Check whether the queue contains no elements."""
        return self.count == 0

    def isFull(self) -> bool:
        """Check whether the queue has reached its capacity."""
        return self.count == self.k