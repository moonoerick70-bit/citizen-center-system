# Citizen Service Centre Queue and Records Management System
**Course:** BoCS2080 – Data Structures and Algorithms  
**Language:** Python 3

## 1. Overview
A menu-driven application for registering citizen clients, creating service requests, managing normal and priority queues, tracking completed/cancelled requests, searching and sorting records, exploring service/referral structures, and saving records.

## 2. Requirements
- Python 3.9 or later
- No third-party packages are required.

## 3. Run the application
Open a terminal in this folder and run:

```bash
python main.py
```

On first launch, the program creates 30 sample clients and saves them in `data/`. On later launches, saved records are loaded automatically.

## 4. Run tests
```bash
python -m unittest discover -s tests -v
```

## 5. Main menu
The application supports client registration, display, queue management, serving, cancellation/undo, updates, hash/BST/linear/binary search, tree traversals, BFS/DFS referrals, sorted reports, deletion and saving.

## 6. Project structure
- `client.py` – Client record class
- `dynamic_array.py` – Resizable array
- `linked_list.py` – Singly linked list
- `stack.py` – Cancellation undo stack
- `normal_queue.py` – FIFO normal queue
- `priority_queue.py` – Binary max heap
- `service_tree.py` – Service hierarchy tree
- `referral_graph.py` – Department graph with BFS/DFS
- `search_algorithms.py` – Linear and binary search
- `sorting_algorithms.py` – Bubble, merge and quick sort
- `bst.py` – Binary search tree
- `hash_table.py` – Separate-chaining hash table
- `file_manager.py` – JSON/CSV persistence and Client-ID index
- `system_manager.py` – Integration/business logic
- `main.py` – Menu-driven interface
- `tests/` – Automated tests
- `docs/` – Project report, design notes and presentation outline

## 7. Important academic note
This is a complete starter implementation aligned to the supplied brief. Your group should run it, understand every module, adapt it to your lecturer's expectations, record each member's actual contribution, and capture genuine screenshots/test results. Do not claim work or test evidence that your group has not completed.
