class PriorityQueue:
    """Max-priority heap. Urgent=3, appointment=2, normal=1."""
    PRIORITY = {"urgent": 3, "appointment": 2, "normal": 1}

    def __init__(self):
        self.heap = []
        self.counter = 0

    def _key(self, entry):
        client, sequence = entry
        return (self.PRIORITY.get(client.priority, 1), -sequence)

    def enqueue(self, client):
        self.counter += 1
        self.heap.append((client, self.counter))
        self._sift_up(len(self.heap) - 1)

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._key(self.heap[index]) <= self._key(self.heap[parent]):
                break
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def dequeue(self):
        if not self.heap:
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        result = self.heap.pop()[0]
        if self.heap:
            self._sift_down(0)
        return result

    def _sift_down(self, index):
        n = len(self.heap)
        while True:
            left, right, largest = 2 * index + 1, 2 * index + 2, index
            if left < n and self._key(self.heap[left]) > self._key(self.heap[largest]):
                largest = left
            if right < n and self._key(self.heap[right]) > self._key(self.heap[largest]):
                largest = right
            if largest == index:
                break
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest

    def is_empty(self):
        return len(self.heap) == 0

    def display(self):
        # Work on a copy so displaying the queue does not change the live heap.
        copy = PriorityQueue()
        copy.heap = self.heap[:]
        copy.counter = self.counter
        result = []
        while not copy.is_empty():
            result.append(copy.dequeue())
        return result

    def remove(self, client_id):
        for i, entry in enumerate(self.heap):
            if entry[0].client_id == str(client_id):
                self.heap[i], self.heap[-1] = self.heap[-1], self.heap[i]
                removed = self.heap.pop()[0]
                if i < len(self.heap):
                    self._sift_up(i)
                    self._sift_down(i)
                return removed
        return None
