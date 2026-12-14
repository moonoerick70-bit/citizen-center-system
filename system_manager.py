from datetime import datetime
from dynamic_array import DynamicArray
from linked_list import LinkedList
from normal_queue import NormalQueue
from priority_queue import PriorityQueue
from stack import Stack
from service_tree import ServiceTree
from referral_graph import ReferralGraph
from bst import BST
from hash_table import HashTable
from file_manager import FileManager
from search_algorithms import linear_search, binary_search
from sorting_algorithms import bubble_sort, merge_sort, quick_sort
from client import Client

class CitizenServiceSystem:
    def __init__(self, data_dir="data"):
        self.records = DynamicArray()
        self.linked_records = LinkedList()
        self.normal_queue = NormalQueue()
        self.priority_queue = PriorityQueue()
        self.cancel_stack = Stack()
        self.service_tree = ServiceTree()
        self.referral_graph = ReferralGraph()
        self.bst = BST()
        self.hash_table = HashTable()
        self.file_manager = FileManager(data_dir)
        self.completed = []
        self.cancelled = []

    def _rebuild_indexes(self):
        self.linked_records, self.normal_queue = LinkedList(), NormalQueue()
        self.priority_queue, self.bst, self.hash_table = PriorityQueue(), BST(), HashTable()
        self.completed, self.cancelled = [], []
        for client in self.records:
            self.linked_records.insert(client)
            self.bst.insert(client); self.hash_table.insert(client)
            if client.status == "pending":
                (self.priority_queue if client.priority in ("urgent", "appointment") else self.normal_queue).enqueue(client)
            elif client.status == "completed":
                self.completed.append(client)
            elif client.status == "cancelled":
                self.cancelled.append(client)

    def register_client(self, client):
        if self.hash_table.search(client.client_id):
            raise ValueError("Client ID already exists.")
        if not client.full_name.strip() or not client.mobile.strip():
            raise ValueError("Name and mobile number are required.")
        if client.priority not in ("normal", "urgent", "appointment"):
            raise ValueError("Priority must be normal, urgent or appointment.")
        if not client.request_time:
            client.request_time = datetime.now().isoformat(timespec="minutes")
        self.records.append(client)
        self.linked_records.insert(client); self.bst.insert(client); self.hash_table.insert(client)
        (self.priority_queue if client.priority in ("urgent", "appointment") else self.normal_queue).enqueue(client)
        return client

    def update_client(self, client_id, **changes):
        client = self.hash_table.search(client_id)
        if not client: return False
        self.linked_records.update(client_id, **changes)
        self._rebuild_indexes()
        return True

    def get_client(self, client_id):
        return self.hash_table.search(client_id)

    def search_name_or_id(self, query):
        return linear_search(list(self.records), query)

    def serve_next(self):
        client = self.priority_queue.dequeue()
        if client is None:
            client = self.normal_queue.dequeue()
        if client is None: return None
        client.status = "completed"
        client.completed_time = datetime.now().isoformat(timespec="minutes")
        self.completed.append(client)
        return client

    def cancel_request(self, client_id):
        client = self.hash_table.search(client_id)
        if not client or client.status != "pending": return False
        removed = self.priority_queue.remove(client_id)
        if removed is None: removed = self.normal_queue.remove(client_id)
        if removed is None: return False
        old_status = client.status
        client.status = "cancelled"
        self.cancelled.append(client)
        self.cancel_stack.push((client, old_status))
        return True

    def undo_cancellation(self):
        item = self.cancel_stack.pop()
        if item is None: return None
        client, old_status = item
        client.status = old_status
        if client in self.cancelled: self.cancelled.remove(client)
        (self.priority_queue if client.priority in ("urgent", "appointment") else self.normal_queue).enqueue(client)
        return client

    def pending(self):
        return [c for c in self.records if c.status == "pending"]

    def report(self, report_type="pending", sort_by="name"):
        if report_type == "completed": rows = [c for c in self.records if c.status == "completed"]
        elif report_type == "cancelled": rows = [c for c in self.records if c.status == "cancelled"]
        elif report_type == "waiting": rows = self.pending()
        else: rows = self.pending()
        now = datetime.now()
        def wait(c):
            try: return (now - datetime.fromisoformat(c.request_time)).total_seconds()
            except Exception: return 0
        keys = {
            "name": lambda c: c.full_name.lower(),
            "waiting": wait,
            "priority": lambda c: {"urgent": 3, "appointment": 2, "normal": 1}.get(c.priority, 1),
            "date": lambda c: c.request_time or ""
        }
        return merge_sort(rows, keys.get(sort_by, keys["name"]))

    def binary_search_id(self, client_id):
        ordered = merge_sort(list(self.records), lambda c: c.client_id.lower())
        return binary_search(ordered, client_id)

    def save(self):
        self.file_manager.save(list(self.records))

    def load(self):
        loaded = self.file_manager.load(Client)
        self.records = DynamicArray()
        for client in loaded: self.records.append(client)
        self._rebuild_indexes()
        return len(loaded)

    def seed_if_empty(self, clients):
        if len(self.records) == 0:
            for client in clients: self.records.append(client)
            self._rebuild_indexes()
