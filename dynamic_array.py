class DynamicArray:
    """A simple resizable array implemented without using a list as its storage."""
    def __init__(self):
        self.capacity = 4
        self.size = 0
        self.data = [None] * self.capacity

    def append(self, item):
        if self.size == self.capacity:
            self._resize(self.capacity * 2)
        self.data[self.size] = item
        self.size += 1

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
        self.capacity = new_capacity

    def get(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Array index out of range")
        return self.data[index]

    def set(self, index, item):
        if index < 0 or index >= self.size:
            raise IndexError("Array index out of range")
        self.data[index] = item

    def remove_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Array index out of range")
        removed = self.data[index]
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.size - 1] = None
        self.size -= 1
        if self.capacity > 4 and self.size <= self.capacity // 4:
            self._resize(max(4, self.capacity // 2))
        return removed

    def __len__(self):
        return self.size

    def __iter__(self):
        for i in range(self.size):
            yield self.data[i]
