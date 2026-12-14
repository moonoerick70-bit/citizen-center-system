from client import Client
from system_manager import CitizenServiceSystem
from sample_data import create_sample_clients

def show_clients(clients):
    if not clients:
        print("No records found.")
        return
    print(f"{'ID':<8} {'NAME':<22} {'SERVICE':<24} {'PRIORITY':<12} {'STATUS':<12} DESK")
    print("-" * 105)
    for client in clients:
        print(client)

def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value: return value
        print("This field cannot be empty.")

def register(system):
    client_id = read_nonempty("Client ID: ")
    name = read_nonempty("Full name: ")
    mobile = read_nonempty("Mobile number: ")
    service = read_nonempty("Service requested: ")
    priority = input("Priority (normal/appointment/urgent): ").strip().lower() or "normal"
    desk = input("Assigned desk [Reception]: ").strip() or "Reception"
    try:
        system.register_client(Client(client_id, name, mobile, service, priority,
                                       assigned_desk=desk))
        print("Client registered and added to the appropriate queue.")
    except ValueError as error:
        print("Error:", error)

def menu():
    system = CitizenServiceSystem()
    loaded = system.load()
    if loaded == 0:
        system.seed_if_empty(create_sample_clients())
        system.save()
        print("Loaded starter dataset: 30 sample clients.")
    else:
        print(f"Loaded {loaded} saved client records.")

    while True:
        print("""
========== CITIZEN SERVICE CENTRE ==========
1. Register client / create request
2. Display all client records
3. Display normal and priority queues
4. Serve next eligible client
5. Cancel a pending request
6. Undo latest cancellation
7. Update client details
8. Search client (hash table)
9. Search client (BST)
10. Search by name or ID (linear search)
11. Search by Client ID (binary search)
12. Display service tree and traversals
13. Find referral path (BFS / DFS)
14. Generate sorted report
15. Delete client record
16. Save records
0. Save and exit
""")
        choice = input("Select option: ").strip()
        if choice == "1": register(system)
        elif choice == "2": show_clients(list(system.records))
        elif choice == "3":
            print("\\nPRIORITY QUEUE (heap order):"); show_clients(system.priority_queue.display())
            print("\\nNORMAL FIFO QUEUE:"); show_clients(system.normal_queue.display())
        elif choice == "4":
            client = system.serve_next()
            print("Served:", client if client else "No clients are waiting.")
        elif choice == "5":
            cid = input("Client ID to cancel: ").strip()
            print("Cancellation successful." if system.cancel_request(cid) else "Pending request not found.")
        elif choice == "6":
            client = system.undo_cancellation()
            print("Cancellation undone:", client if client else "No cancellation to undo.")
        elif choice == "7":
            cid = input("Client ID to update: ").strip()
            client = system.get_client(cid)
            if not client: print("Client not found.")
            else:
                print("Leave a field blank to keep its current value.")
                changes = {}
                for field in ("full_name", "mobile", "service", "priority", "assigned_desk"):
                    value = input(f"{field} [{getattr(client, field)}]: ").strip()
                    if value: changes[field] = value.lower() if field == "priority" else value
                print("Updated." if system.update_client(cid, **changes) else "Update failed.")
        elif choice == "8":
            client = system.hash_table.search(input("Client ID: ").strip())
            print(client if client else "Client not found.")
        elif choice == "9":
            client = system.bst.search(input("Client ID: ").strip())
            print(client if client else "Client not found.")
        elif choice == "10":
            client = system.search_name_or_id(input("Enter name or Client ID: ").strip())
            print(client if client else "Client not found.")
        elif choice == "11":
            client = system.binary_search_id(input("Client ID: ").strip())
            print(client if client else "Client not found.")
        elif choice == "12":
            print("\\nSERVICE TREE")
            print("\\n".join(system.service_tree.display()))
            print("Pre-order:", " -> ".join(system.service_tree.preorder()))
            print("Post-order:", " -> ".join(system.service_tree.postorder()))
        elif choice == "13":
            start = input("Start department [Reception]: ").strip() or "Reception"
            target = input("Destination [Collection]: ").strip() or "Collection"
            print("BFS path:", " -> ".join(system.referral_graph.bfs(start, target)) or "No path found")
            print("DFS path:", " -> ".join(system.referral_graph.dfs(start, target)) or "No path found")
        elif choice == "14":
            kind = input("Report (pending/completed/cancelled/waiting): ").strip().lower() or "pending"
            sort_by = input("Sort by (name/waiting/priority/date): ").strip().lower() or "name"
            show_clients(system.report(kind, sort_by))
        elif choice == "15":
            cid = input("Client ID to delete permanently: ").strip()
            client = system.get_client(cid)
            if not client: print("Client not found.")
            elif client.status == "pending":
                print("Cancel or serve pending requests before deleting them.")
            else:
                system.records = type(system.records)()
                # Rebuild without the deleted client.
                for item in list(system.linked_records.traverse()):
                    if item.client_id != cid: system.records.append(item)
                system._rebuild_indexes()
                print("Record deleted.")
        elif choice == "16":
            system.save(); print("Records saved.")
        elif choice == "0":
            system.save(); print("Records saved. Goodbye."); break
        else: print("Invalid option. Try again.")

if __name__ == "__main__":
    menu()
