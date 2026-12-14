class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    def search(self, client_id):
        current = self.head
        while current:
            if current.data.client_id == str(client_id):
                return current.data
            current = current.next
        return None

    def delete(self, client_id):
        previous, current = None, self.head
        while current:
            if current.data.client_id == str(client_id):
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return current.data
            previous, current = current, current.next
        return None

    def update(self, client_id, **changes):
        client = self.search(client_id)
        if client is None:
            return False
        allowed = {"full_name", "mobile", "service", "priority", "assigned_desk"}
        for key, value in changes.items():
            if key in allowed:
                setattr(client, key, value)
        return True

    def traverse(self):
        result, current = [], self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
