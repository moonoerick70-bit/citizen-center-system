import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from client import Client
from system_manager import CitizenServiceSystem
from sample_data import create_sample_clients
from sorting_algorithms import bubble_sort, merge_sort, quick_sort

class SystemTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.system = CitizenServiceSystem(self.tmp)
        self.system.seed_if_empty(create_sample_clients())

    def test_sample_data(self):
        self.assertEqual(len(self.system.records), 30)

    def test_hash_and_bst(self):
        self.assertIsNotNone(self.system.hash_table.search("CSC001"))
        self.assertIsNotNone(self.system.bst.search("CSC001"))

    def test_priority_served_before_normal(self):
        urgent = Client("TEST900", "Urgent Client", "0970000000", "Passport", "urgent")
        normal = Client("TEST901", "Normal Client", "0970000001", "Tax", "normal")
        system = CitizenServiceSystem(self.tmp + "_p")
        system.register_client(normal); system.register_client(urgent)
        self.assertEqual(system.serve_next().client_id, "TEST900")

    def test_cancel_undo(self):
        client = self.system.pending()[0]
        self.assertTrue(self.system.cancel_request(client.client_id))
        self.assertEqual(client.status, "cancelled")
        self.assertEqual(self.system.undo_cancellation().client_id, client.client_id)
        self.assertEqual(client.status, "pending")

    def test_sort_algorithms(self):
        values = [5, 2, 4, 1, 3]
        self.assertEqual(bubble_sort(values, lambda x:x), [1,2,3,4,5])
        self.assertEqual(merge_sort(values, lambda x:x), [1,2,3,4,5])
        self.assertEqual(quick_sort(values, lambda x:x), [1,2,3,4,5])

    def test_save_load(self):
        self.system.save()
        other = CitizenServiceSystem(self.tmp)
        self.assertEqual(other.load(), 30)

if __name__ == "__main__":
    unittest.main()
