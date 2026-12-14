class BSTNode:
    def __init__(self, key, client):
        self.key, self.client = key, client
        self.left = self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, client):
        key = str(client.client_id)
        if self.root is None:
            self.root = BSTNode(key, client); return
        current = self.root
        while True:
            if key == current.key:
                current.client = client; return
            if key < current.key:
                if current.left is None:
                    current.left = BSTNode(key, client); return
                current = current.left
            else:
                if current.right is None:
                    current.right = BSTNode(key, client); return
                current = current.right

    def search(self, key):
        current = self.root
        key = str(key)
        while current:
            if key == current.key: return current.client
            current = current.left if key < current.key else current.right
        return None

    def _min(self, node):
        while node.left: node = node.left
        return node

    def _delete(self, node, key):
        if node is None: return None
        if key < node.key: node.left = self._delete(node.left, key)
        elif key > node.key: node.right = self._delete(node.right, key)
        else:
            if node.left is None: return node.right
            if node.right is None: return node.left
            successor = self._min(node.right)
            node.key, node.client = successor.key, successor.client
            node.right = self._delete(node.right, successor.key)
        return node

    def delete(self, key):
        existed = self.search(key) is not None
        self.root = self._delete(self.root, str(key))
        return existed

    def inorder(self):
        result = []
        def walk(node):
            if node:
                walk(node.left); result.append(node.client); walk(node.right)
        walk(self.root)
        return result
