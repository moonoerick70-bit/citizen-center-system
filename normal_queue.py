class NormalQueue:
    """FIFO queue implemented with a linked structure."""
    class Node:
        def __init__(self, item):
            self.item, self.next = item, None

    def __init__(self):
        self.front_node = self.rear_node = None
        self.size = 0

    def enqueue(self, item):
        node = self.Node(item)
        if self.rear_node is None:
            self.front_node = self.rear_node = node
        else:
            self.rear_node.next = node
            self.rear_node = node
        self.size += 1

    def dequeue(self):
        if self.front_node is None:
            return None
        item = self.front_node.item
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None
        self.size -= 1
        return item

    def front(self):
        return None if self.front_node is None else self.front_node.item

    def is_empty(self):
        return self.front_node is None

    def display(self):
        result, current = [], self.front_node
        while current:
            result.append(current.item)
            current = current.next
        return result

    def remove(self, client_id):
        previous, current = None, self.front_node
        while current:
            if current.item.client_id == str(client_id):
                if previous is None:
                    self.front_node = current.next
                else:
                    previous.next = current.next
                if current is self.rear_node:
                    self.rear_node = previous
                self.size -= 1
                return current.item
            previous, current = current, current.next
        return None
