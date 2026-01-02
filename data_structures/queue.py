from collections import deque


class Queue:
    """FIFO queue backed by collections.deque."""
    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError('dequeue from empty queue')
        return self._items.popleft()

    def __len__(self) -> int:
        return len(self._items)
