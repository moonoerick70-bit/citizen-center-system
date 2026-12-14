class HashTable:
    """Separate chaining hash table keyed by Client ID."""
    def __init__(self, capacity=31):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]

    def _index(self, key):
        total = 0
        for char in str(key):
            total = (total * 31 + ord(char)) % self.capacity
        return total

    def insert(self, client):
        bucket = self.buckets[self._index(client.client_id)]
        for i, existing in enumerate(bucket):
            if existing.client_id == client.client_id:
                bucket[i] = client
                return
        bucket.append(client)

    def search(self, client_id):
        for client in self.buckets[self._index(client_id)]:
            if client.client_id == str(client_id):
                return client
        return None

    def delete(self, client_id):
        bucket = self.buckets[self._index(client_id)]
        for i, client in enumerate(bucket):
            if client.client_id == str(client_id):
                return bucket.pop(i)
        return None
